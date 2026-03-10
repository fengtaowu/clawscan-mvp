# 🛡️ ClawScan MVP

OpenClaw 技能安全审计工具。旨在解决社区中存在的恶意技能风险，保护用户隐私。

## 🚀 核心功能
- **一键扫描**：输入 GitHub 仓库地址即可开始。
- **静态分析**：自动识别 `curl`, `POST`, `env` 等敏感操作。
- **AI 风险评估**：模拟 AI 对代码逻辑进行安全评分。

## 🛠️ 快速开始
如果您想在本地运行：
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🌍 部署说明
本项目已优化，支持在 [Streamlit Community Cloud](https://streamlit.io/cloud) 一键部署。
