# 更多详细内容请参考文档：https://help.aliyun.com/zh/model-studio/qwen-structured-output?spm=a2c4g.11186623.help-menu-2400256.d_0_2_4.13de193cpDraB5&scm=20140722.H_2862209._.OR_help-T_cn~zh-V_1#f459857c61ylp
# 结构化输出章节

from pydantic import BaseModel, Field
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

class UserInfo(BaseModel):
    name: str = Field(description="用户的姓名")
    age: int = Field(description="用户的年龄，单位为岁")

completion = client.chat.completions.parse(
    model="qwen-plus",
    messages=[
        {"role": "system", "content": "提取姓名与年龄信息。"},
        {"role": "user", "content": "我叫刘五，今年25岁。"},
    ],
    response_format=UserInfo,
)

result = completion.choices[0].message.parsed
print(f"姓名：{result.name}，年龄：{result.age}")


'''
import os
import dashscope
import json
import pprint
format = {
  "type": "json_schema",
  "json_schema": {
    "name": "user_info",
    "strict": True,
    "schema": {
      "type": "object",
      "properties": {
        "name": {
          "type": "string",
          "description": "用户姓名"
        },
        "age": {
          "type": "integer",
          "description": "用户年龄"
        },
        "email": {
          "type": "string",
          "description": "邮箱地址"
        }
      },
      "required": ["name", "age" ,"email"],
      "additionalProperties": False
    }
  }
}

messages = [
    {"role": "system","content": "提取信息,未提及的返回空。",},
    {"role": "user","content": "我叫刘五，今年25岁。",},
]
response = dashscope.Generation.call(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    model="qwen-plus",
    messages=messages,
    result_format="message",
    response_format=format,
)
json_object = json.loads(response.output.choices[0].message.content)
print(f"姓名：{json_object['name']}，年龄：{json_object['age']}")
pprint.pprint(json_object)  
'''