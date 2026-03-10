import streamlit as st
from processor import split_text_by_semantics, analyze_content
from generator import generate_images, styles, layouts
from utils import images_to_zip
import io

st.set_page_config(
    page_title="AI-Carousel",
    page_icon="🎠",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': None,
        'Report a bug': None,
        'About': None
    }
)

st.markdown("""
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {display:none;}
        
        .main-header {
            font-size: 2.8rem !important;
            font-weight: 800;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.3rem;
        }
        .sub-header {
            font-size: 1.1rem;
            color: #64748b;
            margin-bottom: 1.5rem;
        }
        .stButton > button {
            border-radius: 12px;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        .css-18e3th9 {
            padding-top: 1.5rem;
        }
        .section-divider {
            margin: 1.5rem 0;
            border: none;
            height: 1px;
            background: linear-gradient(90deg, transparent, #e2e8f0, transparent);
        }
        .info-box {
            background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
            border-radius: 12px;
            padding: 1.2rem;
            border-left: 4px solid #667eea;
        }
        .success-box {
            background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
            border-radius: 12px;
            padding: 1.2rem;
            border-left: 4px solid #22c55e;
        }
        .image-card {
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 2px 12px rgba(0,0,0,0.08);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        .image-card:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 20px rgba(0,0,0,0.12);
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #fafafa 0%, #f5f5f5 100%);
        }
    </style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">长文切分和智绘卡片 🎠</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">智能长文切分 · 一键生成精美卡片</p>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 📝 输入内容")
    
    text_input = st.text_area(
        "粘贴你的长文字",
        height=180,
        placeholder="例如：\n\n第一段：制定每日计划\n每天早上花10分钟制定当天的工作计划，列出最重要的3个任务。\n\n第二段：使用番茄工作法\n专注工作25分钟，然后休息5分钟。"
    )
    
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    
    st.markdown("## 🎨 风格设置")
    
    current_style = st.session_state.get('current_style', 'minimal_white')
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("↔️ 切换风格", use_container_width=True, type="primary"):
            style_names = list(styles.keys())
            current_idx = style_names.index(current_style)
            next_idx = (current_idx + 1) % len(style_names)
            current_style = style_names[next_idx]
            st.session_state['current_style'] = current_style
    
    with col2:
        style = st.selectbox(
            "选择",
            list(styles.keys()),
            index=list(styles.keys()).index(current_style),
            format_func=lambda x: styles[x]["name"],
            label_visibility="collapsed"
        )
        if style != current_style:
            current_style = style
            st.session_state['current_style'] = current_style
    
    st.info(f"**当前风格**：{styles[current_style]['name']}", icon="✨")
    
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    
    st.markdown("## 📐 布局设置")
    current_layout = st.session_state.get('current_layout', 'classic_top')
    
    layout = st.selectbox(
        "选择布局",
        list(layouts.keys()),
        index=list(layouts.keys()).index(current_layout),
        format_func=lambda x: layouts[x]["name"]
    )
    if layout != current_layout:
        current_layout = layout
        st.session_state['current_layout'] = current_layout
    
    st.info(f"**当前布局**：{layouts[current_layout]['name']}", icon="📐")
    
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    
    generate_button = st.button(
        "✨ 生成图片",
        use_container_width=True,
        type="primary"
    )

main_col, right_col = st.columns([3, 1])

with main_col:
    st.markdown("## 🖼️ 预览")
    
    if generate_button and text_input:
        with st.spinner("正在分析文本..."):
            chunks = split_text_by_semantics(text_input)
            content_type = analyze_content(text_input)
        
        if not chunks:
            st.warning("未能切分出有效内容，请检查输入文本。")
        else:
            with st.spinner(f"正在生成 {len(chunks)} 张图片..."):
                images = generate_images(chunks, current_style, current_layout)
            
            st.markdown(f'<div class="success-box"><strong>✅ 成功生成 {len(images)} 张图片！</strong><br>内容类型：{content_type}</div>', unsafe_allow_html=True)
            
            st.markdown("")
            
            for i in range(0, len(images), 3):
                cols = st.columns(3)
                for j in range(3):
                    idx = i + j
                    if idx < len(images):
                        with cols[j]:
                            st.markdown(f'<div class="image-card">', unsafe_allow_html=True)
                            st.image(images[idx], use_container_width=True)
                            st.caption(f"图片 {idx+1}/{len(images)}")
                            st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown("""
            <div class="info-box">
                <strong>👋 开始使用</strong><br><br>
                1. 在左侧输入你的长文字<br>
                2. 选择喜欢的风格和布局<br>
                3. 点击「生成图片」按钮<br><br>
                支持基于"第x段"或句号自动切分！
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
        
        st.markdown("### 📖 使用示例")
        example_text = """第一段：制定每日计划
每天早上花10分钟制定当天的工作计划，列出最重要的3个任务，按照优先级排序。

第二段：使用番茄工作法
专注工作25分钟，然后休息5分钟，每完成4个番茄时间就休息15分钟。

第三段：减少干扰
关闭不必要的通知，创建专注的工作环境，避免社交媒体的干扰。"""
        st.code(example_text, language="text")

with right_col:
    if generate_button and text_input and 'images' in locals():
        st.markdown("## 📥 下载")
        
        zip_buffer = images_to_zip(images)
        st.download_button(
            label="📦 批量下载",
            data=zip_buffer,
            file_name="ai_carousel_images.zip",
            mime="application/zip",
            use_container_width=True
        )
        
        st.markdown("---")
        
        for i, img in enumerate(images, 1):
            img_buffer = io.BytesIO()
            img.save(img_buffer, format='PNG')
            img_buffer.seek(0)
            st.download_button(
                label=f"📷 图片 {i}",
                data=img_buffer,
                file_name=f"carousel_{i}.png",
                mime="image/png",
                use_container_width=True
            )

st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

with st.expander("🔧 技术说明", expanded=False):
    st.markdown("""
    - **智能切分**：基于"第x段"或句号的语义切分算法
    - **预留API**：已预留 DeepSeek API 接口，可扩展 AI 智能切分
    - **丰富风格**：9种精心设计的视觉风格
    - **多种布局**：8种不同的排版布局
    - **一键切换**：快速切换不同风格和布局
    - **风格统一**：整组图片保持一致的视觉风格
    - **本地运行**：无需联网，保护隐私
    """)
