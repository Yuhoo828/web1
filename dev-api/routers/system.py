from flask import Blueprint

api = Blueprint("system", __name__, url_prefix="/system")


@api.get("/user/getInfo")
def user_info():
    return {
        "data": {
            "user": {
                "userId": 1,
                "tenantId": "000000",
                "deptId": 103,
                "userName": "admin",
                "nickName": "疯狂的狮子Li",
                "userType": "sys_user",
                "email": "crazyLionLi@163.com",
                "phonenumber": "15888888888",
                "sex": "1",
                "status": "0",
                "loginIp": "127.0.0.1",
                "loginDate": "2025-11-18 09:09:29",
                "remark": "管理员",
                "createTime": "2025-11-17 15:06:03",
                "deptName": "研发部门",
                "roles": [{
                    "roleId": 1,
                    "roleName": "超级管理员",
                    "roleKey": "superadmin",
                    "roleSort": 1,
                    "dataScope": "1",
                    "status": "0",
                    "flag": False,
                }],
            },
            "permissions": ["*:*:*"],
            "roles": ["superadmin"],
        },
    }


@api.get("/menu/getRouters")
def get_routers():
    return {
        "data": [
            {
                "name": "Stub",
                "path": "/",
                "hidden": True,
                "component": "Layout",
                "children": [
                    {
                        "name": "InspectionStub",
                        "path": "inspection",
                        "component": "inspection/index",
                        "meta": {"title": "巡检配置", "icon": "#"},
                    },
                    {
                        "name": "AlarmStub",
                        "path": "alarm",
                        "component": "alarm/index",
                        "meta": {"title": "告警配置", "icon": "#"},
                    },
                    {
                        "name": "DeviceStub",
                        "path": "device",
                        "component": "device/index",
                        "meta": {"title": "设备管理", "icon": "#"},
                    },
                ],
            },
            # {
            #     "name": "Activity",
            #     "path": "/activity",
            #     "meta": {"title": "实时动态", "icon": "#"},
            # },
            # {
            #     "name": "Camera",
            #     "path": "/camera",
            #     "meta": {"title": "堆场监控", "icon": "#"},
            # },
            {
                "name": "Inspection",
                "path": "/inspection",
                "meta": {"title": "巡检配置", "icon": "my-task"},
            },
            {
                "name": "Record",
                "path": "/record",
                "component": "Layout",
                "redirect": "noRedirect",
                "alwaysShow": True,
                "meta": {"title": "记录查询", "icon": "my-task"},
                "children": [
                    {
                        "name": "Temperature",
                        "path": "temperature",
                        "component": "record/temperature/index",
                        "meta": {
                            "title": "温度检测记录",
                            "icon": "#",
                        },
                    },
                    {
                        "name": "Fault",
                        "path": "fault",
                        "component": "record/fault/index",
                        "meta": {"title": "设备故障记录", "icon": "#"},
                    },
                ],
            },
            {
                "name": "Alarm",
                "path": "/alarm",
                "meta": {"title": "告警配置", "icon": "my-task"},
            },
            {
                "name": "Device",
                "path": "/device",
                "meta": {"title": "设备管理", "icon": "my-task"},
            },
        ]
    }
