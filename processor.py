def split_text_by_semantics(text):
    """
    基于语义切分文本
    当前实现：基于关键词模拟逻辑
    预留：DeepSeek API 接口位置
    """
    if not text:
        return []
    
    result = []
    
    # 检查是否有"第x段"关键词
    if "第" in text and "段" in text:
        import re
        pattern = r'第[一二三四五六七八九十\d]+段'
        parts = re.split(pattern, text)
        parts = [p.strip() for p in parts if p.strip()]
        return parts
    
    # 否则基于句号切分
    sentences = []
    current_sentence = ""
    
    for char in text:
        current_sentence += char
        if char in ['。', '.', '！', '!', '？', '?']:
            sentences.append(current_sentence.strip())
            current_sentence = ""
    
    if current_sentence.strip():
        sentences.append(current_sentence.strip())
    
    # 合并短句，控制每段长度
    chunks = []
    current_chunk = ""
    
    for sentence in sentences:
        if len(current_chunk) + len(sentence) <= 300:
            current_chunk += sentence
        else:
            if current_chunk:
                chunks.append(current_chunk)
            current_chunk = sentence
    
    if current_chunk:
        chunks.append(current_chunk)
    
    return chunks

def analyze_content(text):
    """分析内容类型"""
    text_lower = text.lower()
    
    if any(keyword in text_lower for keyword in ['教程', '步骤', '如何', '方法']):
        return 'tutorial'
    elif any(keyword in text_lower for keyword in ['清单', '列表', 'todo']):
        return 'list'
    elif any(keyword in text_lower for keyword in ['对比', '比较']):
        return 'comparison'
    elif any(keyword in text_lower for keyword in ['故事', '经历', '体验']):
        return 'story'
    else:
        return 'general'

# 预留 DeepSeek API 接口位置
"""
def split_text_with_deepseek(text, api_key=None):
    # 预留：使用 DeepSeek API 进行智能切分和标题润色
    # 实现步骤：
    # 1. 构建 DeepSeek API 请求
    # 2. 发送文本内容
    # 3. 获取切分后的段落和优化后的标题
    # 4. 返回结构化数据
    pass
"""
