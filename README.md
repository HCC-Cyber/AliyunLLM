
# 阿里云文档: https://help.aliyun.com/zh/model-studio/text-generation?spm=a2c4g.11186623.help-menu-2400256.d_0_2_0.1e55e2c9YO6Bt9&scm=20140722.H_2841718._.OR_help-T_cn~zh-V_1#13b6bfcdd0as5
# 阿里云组件: https://bailian.console.aliyun.com/?spm=a2c4g.11186623.0.0.21b2276cPejGgm&tab=app#/plugin-market/prompt
# vllm部署：https://qwen.readthedocs.io/zh-cn/latest/deployment/vllm.html
# qwen2.5部署：https://github.com/QwenLM/Qwen2.5-Omni/blob/main/README_CN.md#-docker
# deepseek文档: https://api-docs.deepseek.com/zh-cn/guides/thinking_mode
# kimi文档: https://platform.moonshot.cn/docs/api/chat#%E5%85%AC%E5%BC%80%E7%9A%84%E6%9C%8D%E5%8A%A1%E5%9C%B0%E5%9D%80

应用于生产环境
多轮对话会带来巨大的 Token 消耗，且容易超出大模型上下文最大长度导致报错。以下策略可帮助您有效管理上下文与控制成本。

1. 上下文管理
messages 数组会随对话轮次增加而变长，最终可能超出模型的 Token 限制。建议参考以下内容，在对话过程中管理上下文长度。

1.1. 上下文截断
当对话历史过长时，保留最近的 N 轮对话历史。该方式实现简单，但会丢失较早的对话信息。

1.2. 滚动摘要
为了在不丢失核心信息的前提下动态压缩对话历史，控制上下文长度，可随着对话的进行对上下文进行摘要：

a. 对话历史达到一定长度（如上下文长度最大值的 70%）时，将对话历史中较早的部分（如前一半）提取出来，发起独立 API 调用使大模型对这部分内容生成“记忆摘要”；

b. 构建下一次请求时，用“记忆摘要”替换冗长的对话历史，并拼接最近的几轮对话。

1.3. 向量化召回
滚动摘要会丢失部分信息，为了使模型可以从海量对话历史中“回忆”起相关信息，可将对话管理从“线性传递”转变为“按需检索”：

a. 每轮对话结束后，将该轮对话存入向量数据库；

b. 用户提问时，通过相似度检索相关对话记录；

c. 将检索到的对话记录与最近的用户输入拼接后输入大模型。  

2. 成本控制
输入 Token 数会随着对话轮数增加，显著增加使用成本，以下成本管理策略供您参考。

2.1. 减少输入 Token
通过上文介绍的上下文管理策略减少输入 Token，降低成本。

2.2. 使用支持上下文缓存的模型
发起多轮对话请求时，messages 部分会重复计算并计费。阿里云百炼对qwen-max、qwen-plus等模型提供了上下文缓存功能，可以降低使用成本并提升响应速度，建议优先使用支持上下文缓存的模型。


