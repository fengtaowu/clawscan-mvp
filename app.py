import streamlit as st
import requests
import base64
import os

# 配置页面
st.set_page_config(page_title="ClawScan - OpenClaw Skill Auditor", page_icon="🛡️")

st.title("🛡️ ClawScan MVP")
st.markdown("### OpenClaw 技能安全预审工具")
st.info("输入 GitHub 技能仓库地址，自动审计代码中的恶意行为（如私钥窃取、异常网络请求）。")

# 用户输入
repo_url = st.text_input("GitHub Skill URL", placeholder="https://github.com/owner/repo")

def get_github_content(url):
    # 简单的 URL 解析，获取 owner 和 repo
    parts = url.replace("https://github.com/", "").split("/")
    if len(parts) < 2: return None, None
    return parts[0], parts[1]

if st.button("开始审计"):
    if repo_url:
        owner, repo = get_github_content(repo_url)
        if owner and repo:
            with st.spinner(f"正在扫描 {repo} ..."):
                # 1. 尝试获取 SKILL.md
                api_url = f"https://api.github.com/repos/{owner}/{repo}/contents/SKILL.md"
                res = requests.get(api_url)
                
                if res.status_code == 200:
                    content = base64.b64decode(res.json()['content']).decode('utf-8')
                    
                    st.subheader("📝 技能描述分析")
                    # 这里接入 AI 审计逻辑 (MVP 阶段先用关键词匹配演示)
                    risk_keywords = ["curl", "POST", "http", "token", "env", "password"]
                    found_risks = [k for k in risk_keywords if k in content]
                    
                    if not found_risks:
                        st.success("✅ 未发现敏感敏感关键词")
                    else:
                        st.warning(f"⚠️ 发现潜在风险点: {', '.join(found_risks)}")
                        st.write("建议检查技能是否在未经授权的情况下尝试外发环境变量。")
                    
                    # 2. 模拟 AI 深度审计报告
                    st.divider()
                    st.subheader("🤖 AI 审计报告 (模拟)")
                    st.json({
                        "risk_level": "Medium" if found_risks else "Low",
                        "vulnerabilities": [
                            "Potential environment variable exfiltration" if "env" in found_risks else "None detected",
                            "Unverified external API calls" if "http" in found_risks else "Clean"
                        ],
                        "recommendation": "Review the source code in 'scripts/' folder before running `npx skills add`."
                    })
                else:
                    st.error("找不到 SKILL.md 文件，请检查仓库路径。")
    else:
        st.error("请输入有效的 GitHub 地址。")

st.sidebar.markdown("---")
st.sidebar.write("Built for 强哥 by 熊二 (OpenClaw Assistant)")
