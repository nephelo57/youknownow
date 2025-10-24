import requests
import os
import json
import pytest
import allure

@allure.feature("YesAPI 用户注册接口")
@allure.story("App.User.RegisterExt")
def test_register_user():
    url = "https://api.yesapi.net/"
    payload = {
        "s": "App.User.RegisterExt",
        # 默认写死 APP_KEY，Jenkins 上会用环境变量覆盖
        "app_key": os.getenv("YESAPI_APP_KEY", "E8E08E2F7D9979D460EEC73BD4532EEC"),
        "sign": os.getenv("YESAPI_APP_SECRET", "dummy_secret"),
        "username": "test_user",
        "password": "123456",
        "extra_data": json.dumps({"email": "test@example.com"})
    }

    response = requests.post(url, data=payload)
    data = response.json()

    with allure.step("检查接口返回码"):
        assert data.get("err_code") == 0, f"接口调用失败: {data}"

    with allure.step("检查返回数据结构"):
        assert "data" in data, "返回缺少 data 字段"
