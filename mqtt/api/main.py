"""
AWTRIX MQTT API 服务
提供 HTTP API 接口，将请求转发到 MQTT Broker，控制 AWTRIX 设备
"""
import logging
from contextlib import asynccontextmanager
from typing import Optional, Dict, Any, List, Union

from fastapi import FastAPI, HTTPException, Header, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from config import settings
from mqtt_client import mqtt_client

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


# ============================================================================
# 数据模型
# ============================================================================


class NotifyRequest(BaseModel):
    """通知请求模型"""

    text: str = Field(..., description="显示的文字内容")
    color: Optional[str] = Field("#FFFFFF", description="文字颜色（十六进制或 RGB 数组）")
    icon: Optional[Union[int, str]] = Field(None, description="图标 ID")
    duration: Optional[int] = Field(10, description="显示时长（秒）")
    repeat: Optional[int] = Field(1, description="重复次数，-1 为无限循环")
    hold: Optional[bool] = Field(False, description="是否持续显示")

    class Config:
        json_schema_extra = {
            "example": {
                "text": "Hello AWTRIX!",
                "color": "#00FF00",
                "icon": 1234,
                "duration": 10,
                "repeat": 1,
            }
        }


class CustomAppRequest(BaseModel):
    """自定义应用请求模型"""

    text: str = Field(..., description="显示的文字内容")
    color: Optional[str] = Field("#FFFFFF", description="文字颜色")
    icon: Optional[Union[int, str]] = Field(None, description="图标 ID")
    repeat: Optional[int] = Field(-1, description="重复次数")
    duration: Optional[int] = Field(None, description="显示时长（秒）")

    class Config:
        json_schema_extra = {
            "example": {"text": "Temperature: 25°C", "color": "#FF6347", "icon": 2422}
        }


class SettingsRequest(BaseModel):
    """设置请求模型"""

    BRI: Optional[int] = Field(None, ge=0, le=255, description="亮度 (0-255)")
    ABRI: Optional[bool] = Field(None, description="自动亮度")
    TMODE: Optional[int] = Field(None, ge=0, le=6, description="时间模式 (0-6)")
    TIM: Optional[bool] = Field(None, description="启用时间应用")
    DAT: Optional[bool] = Field(None, description="启用日期应用")
    TEMP: Optional[bool] = Field(None, description="启用温度应用")
    HUM: Optional[bool] = Field(None, description="启用湿度应用")
    BAT: Optional[bool] = Field(None, description="启用电池应用")
    ATIME: Optional[int] = Field(None, description="应用显示时长（秒）")
    SSPEED: Optional[int] = Field(None, description="滚动速度（百分比）")

    class Config:
        json_schema_extra = {"example": {"BRI": 100, "TIM": True, "DAT": True}}


class PowerRequest(BaseModel):
    """电源控制请求模型"""

    power: bool = Field(..., description="开启或关闭显示")


class ApiResponse(BaseModel):
    """API 响应模型"""

    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None


# ============================================================================
# 应用生命周期
# ============================================================================


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用启动和关闭事件"""
    # 启动时连接 MQTT
    logger.info("正在启动 AWTRIX MQTT API 服务...")
    if mqtt_client.connect():
        logger.info("✓ MQTT 客户端已连接")
    else:
        logger.error("✗ MQTT 客户端连接失败")

    yield

    # 关闭时断开 MQTT
    logger.info("正在关闭服务...")
    mqtt_client.disconnect()
    logger.info("✓ 服务已关闭")


# ============================================================================
# FastAPI 应用
# ============================================================================

app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION,
    description="""
    ## AWTRIX MQTT 消息推送 API

    通过 HTTP API 向 AWTRIX 设备发送消息，底层使用 MQTT 协议。

    ### 功能
    - 发送通知消息
    - 创建自定义应用
    - 修改设备设置
    - 控制设备电源

    ### 使用方法
    所有 API 请求都会转换为 MQTT 消息并发送到 Broker。
    """,
    lifespan=lifespan,
)

# CORS 中间件（允许跨域请求）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================================
# 辅助函数
# ============================================================================


def verify_api_key(x_api_key: Optional[str] = Header(None)):
    """验证 API Key（如果配置了）"""
    if settings.API_KEY and x_api_key != settings.API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的 API Key",
        )


def build_topic(path: str) -> str:
    """构建 MQTT 主题"""
    return f"{settings.AWTRIX_TOPIC_PREFIX}/{path}"


# ============================================================================
# API 端点
# ============================================================================


@app.get("/", response_model=ApiResponse)
async def root():
    """API 根路径"""
    return ApiResponse(
        success=True,
        message="AWTRIX MQTT API 服务运行中",
        data={
            "version": settings.API_VERSION,
            "mqtt_connected": mqtt_client.connected,
        },
    )


@app.get("/health", response_model=ApiResponse)
async def health_check():
    """健康检查"""
    return ApiResponse(
        success=mqtt_client.connected,
        message="MQTT 已连接" if mqtt_client.connected else "MQTT 未连接",
        data={"mqtt_connected": mqtt_client.connected},
    )


@app.post("/notify", response_model=ApiResponse)
async def send_notification(
    request: NotifyRequest, x_api_key: Optional[str] = Header(None)
):
    """
    发送通知到 AWTRIX 设备

    通知会临时显示在设备上，显示完成后自动返回时钟界面。
    """
    verify_api_key(x_api_key)

    # 构建消息负载
    payload = {"text": request.text}

    if request.color:
        payload["color"] = request.color
    if request.icon is not None:
        payload["icon"] = request.icon
    if request.hold:
        payload["hold"] = True
    elif request.duration:
        payload["duration"] = request.duration
    if request.repeat is not None:
        payload["repeat"] = request.repeat

    # 发布到 MQTT
    topic = build_topic("notify")
    success = mqtt_client.publish(topic, payload)

    if success:
        return ApiResponse(success=True, message="通知已发送", data=payload)
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="发送通知失败，请检查 MQTT 连接",
        )


@app.post("/custom/{app_name}", response_model=ApiResponse)
async def send_custom_app(
    app_name: str, request: CustomAppRequest, x_api_key: Optional[str] = Header(None)
):
    """
    创建或更新自定义应用

    自定义应用会加入应用循环，定期显示。
    """
    verify_api_key(x_api_key)

    # 构建消息负载
    payload = {"text": request.text}

    if request.color:
        payload["color"] = request.color
    if request.icon is not None:
        payload["icon"] = request.icon
    if request.repeat is not None:
        payload["repeat"] = request.repeat
    if request.duration:
        payload["duration"] = request.duration

    # 发布到 MQTT
    topic = build_topic(f"custom/{app_name}")
    success = mqtt_client.publish(topic, payload)

    if success:
        return ApiResponse(
            success=True, message=f"自定义应用 '{app_name}' 已创建", data=payload
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="创建自定义应用失败",
        )


@app.delete("/custom/{app_name}", response_model=ApiResponse)
async def delete_custom_app(app_name: str, x_api_key: Optional[str] = Header(None)):
    """
    删除自定义应用

    发送空消息到对应主题即可删除应用。
    """
    verify_api_key(x_api_key)

    topic = build_topic(f"custom/{app_name}")
    success = mqtt_client.publish(topic, {})

    if success:
        return ApiResponse(success=True, message=f"自定义应用 '{app_name}' 已删除")
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="删除应用失败"
        )


@app.post("/settings", response_model=ApiResponse)
async def update_settings(
    request: SettingsRequest, x_api_key: Optional[str] = Header(None)
):
    """
    修改 AWTRIX 设备设置

    只需要提供要修改的设置项，其他设置保持不变。
    """
    verify_api_key(x_api_key)

    # 只发送非空的设置项
    payload = request.model_dump(exclude_none=True)

    if not payload:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="没有提供任何设置项"
        )

    topic = build_topic("settings")
    success = mqtt_client.publish(topic, payload)

    if success:
        return ApiResponse(success=True, message="设置已更新", data=payload)
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="更新设置失败"
        )


@app.post("/power", response_model=ApiResponse)
async def control_power(
    request: PowerRequest, x_api_key: Optional[str] = Header(None)
):
    """
    控制设备电源（开/关显示）
    """
    verify_api_key(x_api_key)

    payload = {"power": request.power}
    topic = build_topic("power")
    success = mqtt_client.publish(topic, payload)

    if success:
        return ApiResponse(
            success=True,
            message=f"设备已{'开启' if request.power else '关闭'}",
            data=payload,
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="电源控制失败"
        )


@app.post("/dismiss", response_model=ApiResponse)
async def dismiss_notification(x_api_key: Optional[str] = Header(None)):
    """
    清除当前通知（用于清除 hold=true 的通知）
    """
    verify_api_key(x_api_key)

    topic = build_topic("notify/dismiss")
    success = mqtt_client.publish(topic, {})

    if success:
        return ApiResponse(success=True, message="通知已清除")
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="清除通知失败"
        )


@app.post("/reboot", response_model=ApiResponse)
async def reboot_device(x_api_key: Optional[str] = Header(None)):
    """
    重启 AWTRIX 设备
    """
    verify_api_key(x_api_key)

    topic = build_topic("reboot")
    success = mqtt_client.publish(topic, {})

    if success:
        return ApiResponse(success=True, message="设备正在重启")
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="重启设备失败"
        )


# ============================================================================
# 启动服务
# ============================================================================

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=True,
        log_level="info",
    )
