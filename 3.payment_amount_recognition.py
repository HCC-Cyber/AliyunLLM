from openai import OpenAI
import os
import base64

def encode_image(image_path):
    """将本地图片编码为base64字符串"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

client = OpenAI(
    # 各地域的API Key不同。获取API Key：https://help.aliyun.com/zh/model-studio/get-api-key
    # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx"
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    # 以下是北京地域base_url，如果使用新加坡地域的模型，需要将base_url替换为：https://dashscope-intl.aliyuncs.com/compatible-mode/v1
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

# 编码本地图片
image_path = "payment.jpg"  # 本地图片文件
base64_image = encode_image(image_path)

messages = [
    {
        "role": "user",
        "content": [
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/jpeg;base64,{base64_image}"  # 使用base64编码的本地图片
                },
            },
            {"type": "text", "text": "请查看图片中的支付金额是多少？只回答我一个数字，不要写任何多余的文字。"},
        ],
    }
]

completion = client.chat.completions.create(
    model="qwen3-vl-plus",  # 可按需更换为其它多模态模型，并修改相应的 messages
    messages=messages,
)
print(completion.choices[0].message.content)




'''
# 使用dashscope-python-sdk调用多模态模型识别支付金额的示例代码
from dashscope import MultiModalConversation
import os

def recognize_payment_amount():
    """使用DashScope识别支付金额"""
    # 设置API Key
    api_key = os.getenv("DASHSCOPE_API_KEY")
    if not api_key:
        print("错误：未设置DASHSCOPE_API_KEY环境变量")
        return

    # 使用DashScope多模态API
    messages = [
        {
            "role": "user",
            "content": [
                {
                    "image": "file://payment.jpg"  # 本地图片路径
                },
                {
                    "text": "请查看图片中的支付金额是多少？只回答我一个数字，不要写任何多余的文字。"
                }
            ]
        }
    ]

    response = MultiModalConversation.call(
        model='qwen-vl-plus',
        messages=messages
    )

    # 打印结果
    print(response.output.choices[0].message.content)

if __name__ == "__main__":
    recognize_payment_amount()

'''