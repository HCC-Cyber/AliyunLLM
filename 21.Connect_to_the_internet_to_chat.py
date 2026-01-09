import os
from openai import OpenAI

client = OpenAI(
    # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
completion = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "上证指数是多少？"},
    ],
    extra_body={
                "enable_search": True, # 开启联网搜索
                "search_options": {"search_strategy": "max" }, # 配置搜索策略为高性能模式,日常查询建议使用默认的 turbo 策略。对于需要高精度、多源交叉验证的研究或报告生成场景，可选择 max或agent 策略。英文场景推荐使用agent。
                # "forced_search": True,  # 强制联网搜索 
                        
                }
)
print(completion.choices[0].message.content)

'''
import os
import dashscope

response = dashscope.Generation.call(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    model="qwen-plus",
    messages=[{"role": "user", "content": "foc算法如何设计？"}],
    enable_search=True,
    search_options={
        "search_strategy": "max",  # 配置搜索策略为高性能模式
        "enable_source": True,     # 调用搜索来源，必须开启才能使用角标标注
        "search_options": {"enable_search_extension": True}, # 开启垂域搜索，当用户查询天气、股票价格等信息时，通用的网页搜索结果可能不够精确。可开启垂域搜索功能，使模型参考检索到的垂直领域数据，以获取更精准的结果。
        "enable_citation": True,     # 开启角标标注
        "citation_format": "[ref_<number>]", # 设置角标样式
        # "forced_search": True,  # 强制联网搜索
    },
    result_format="message",
)
print("="*20 + "搜索结果" + "="*20)
for web in response.output.search_info["search_results"]:
    print(f"[{web['index']}]: [{web['title']}]({web['url']})")
print("="*20 + "回复内容" + "="*20)
print(response.output.choices[0].message.content)
'''