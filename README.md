# 🤖 AI投研团队 — 多Agent协作投资决策系统

基于 **LangGraph + DeepSeek** 构建的多Agent协作A股投资分析系统。5位AI分析师各司其职，首席投资官（CIO）综合决策，自动生成专业级投资备忘录。

## 系统架构

```
用户输入股票代码
        │
        ▼
  ┌─────────────┐
  │ LangGraph   │
  │ 工作流编排    │
  └─────┬───────┘
        │
        ├──→ 🌍 宏观经济分析师  ──→ GDP/CPI/PMI/M2/SHIBOR
        ├──→ 🏭 行业研究员      ──→ 行业景气度/资金流向/竞争格局
        ├──→ 📊 财务分析师      ──→ 三大报表/盈利能力/偿债能力
        ├──→ 📰 舆情分析师      ──→ 新闻舆情/市场情绪
        └──→ ⚠️ 风控分析师      ──→ 估值/技术/财务/流动性风险
                    │
                    ▼
            👔 首席投资官(CIO)
                    │
                    ▼
            📋 投资备忘录
```

## 技术栈

| 组件 | 技术 |
|------|------|
| Agent 框架 | LangGraph (LangChain 生态) |
| 大模型 | DeepSeek-V3 (via 硅基流动) |
| 数据源 | AkShare (免费 A股数据) |
| Web 界面 | Streamlit |
| 语言 | Python 3.11+ |

---

## 快速开始（本地运行）

### 1. 克隆项目

```bash
git clone https://github.com/your-username/multi-agent-investment.git
cd multi-agent-investment
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 API Key

复制 `.env.example` 为 `.env`，填入你的 DeepSeek API Key：

```bash
cp .env.example .env
```

```env
DEEPSEEK_API_KEY=sk-your_actual_api_key
DEEPSEEK_BASE_URL=https://api.siliconflow.cn/v1
DEEPSEEK_MODEL=deepseek-ai/DeepSeek-V3
```

> 可在 [硅基流动](https://siliconflow.cn/) 或 [DeepSeek 官方](https://platform.deepseek.com/) 免费获取 API Key。

### 4. 启动应用

```bash
streamlit run app.py
```

浏览器会自动打开 `http://localhost:8501`，输入股票代码开始分析。

---

## 部署上线（让别人也能用）

### 方式一：Streamlit Community Cloud（推荐，免费）

最简单的方式，无需服务器，别人通过网址直接访问。

**步骤：**

1. 将项目推送到 GitHub 公开仓库
2. 打开 [share.streamlit.io](https://share.streamlit.io/)，用 GitHub 账号登录
3. 点击 **New app**，选择你的仓库，Main file 填 `app.py`
4. 在 **Advanced settings > Secrets** 中填入：
   ```toml
   DEEPSEEK_API_KEY = "sk-your_actual_api_key"
   DEEPSEEK_BASE_URL = "https://api.siliconflow.cn/v1"
   DEEPSEEK_MODEL = "deepseek-ai/DeepSeek-V3"
   ```
5. 点击 **Deploy**，等待部署完成，即可获得公开网址

> 注意：Streamlit Cloud 免费版有资源限制，适合演示用途。

### 方式二：Docker 部署

适合部署到自己的云服务器（阿里云、腾讯云等）。

```bash
# 构建镜像
docker build -t ai-investment .

# 运行容器（替换为你的 API Key）
docker run -d \
  -p 8501:8501 \
  -e DEEPSEEK_API_KEY=sk-your_key \
  -e DEEPSEEK_BASE_URL=https://api.siliconflow.cn/v1 \
  -e DEEPSEEK_MODEL=deepseek-ai/DeepSeek-V3 \
  ai-investment
```

访问 `http://your-server-ip:8501` 即可使用。

### 方式三：HuggingFace Spaces（免费）

1. 在 [huggingface.co/spaces](https://huggingface.co/spaces) 创建新 Space，选择 Streamlit SDK
2. 上传项目代码
3. 在 Settings > Secrets 中添加 `DEEPSEEK_API_KEY` 等环境变量
4. 自动部署，获得公开网址

---

## 项目结构

```
multi-agent-investment/
├── app.py                    # Streamlit Web 应用入口
├── requirements.txt          # Python 依赖（部署用）
├── Dockerfile                # Docker 部署配置
├── src/
│   ├── config.py             # 配置管理（支持 .env 和 Streamlit Secrets）
│   ├── llm.py                # DeepSeek 模型初始化
│   ├── graph.py              # LangGraph 多Agent工作流编排
│   ├── report.py             # 投资备忘录渲染
│   ├── tools/                # Agent 可调用的数据工具
│   │   ├── market_data.py    # 个股行情数据 (AkShare)
│   │   ├── financial_data.py # 财务报表数据
│   │   ├── macro_data.py     # 宏观经济数据
│   │   └── news_data.py      # 新闻舆情数据
│   └── agents/               # 各 Agent 定义
│       ├── macro_agent.py    # 宏观分析 Agent
│       ├── industry_agent.py # 行业研究 Agent
│       ├── financial_agent.py# 财务分析 Agent
│       ├── sentiment_agent.py# 舆情监测 Agent
│       ├── risk_agent.py     # 风控 Agent
│       └── cio_agent.py      # CIO 决策 Agent
├── .env.example              # 环境变量模板
├── .streamlit/
│   └── secrets.toml.example  # Streamlit Secrets 模板
├── pyproject.toml
└── README.md
```

## 工作原理

1. **用户输入** 6位A股股票代码（如 `600519`）
2. **LangGraph 编排** 5位分析师Agent依次执行分析任务
3. 每位Agent通过 **Function Calling** 自主调用 AkShare 工具获取实时数据
4. 各Agent基于数据产出结构化分析报告
5. **CIO Agent** 综合5份报告，生成最终投资备忘录
6. **Streamlit** 实时展示分析进度和结果

## 示例

输入 `600519`（贵州茅台），系统将产出：

- 宏观经济环境分析（GDP/CPI/PMI 走势解读）
- 白酒行业深度分析（景气度、竞争格局、资金流向）
- 公司财务健康度评估（三大报表拆解）
- 市场舆情监测（新闻热度、情绪倾向）
- 投资风险评估（多维度风险矩阵）
- **最终投资备忘录**（评级 + 核心逻辑 + 风险提示 + 操作建议）

## 免责声明

本项目为学习研究性质的技术演示，所有分析报告由AI自动生成，**不构成任何投资建议**。投资有风险，入市需谨慎。

## License

MIT
