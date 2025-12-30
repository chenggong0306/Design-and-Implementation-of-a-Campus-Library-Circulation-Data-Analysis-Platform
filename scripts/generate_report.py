# -*- coding: utf-8 -*-
"""
课程报告Word文档生成脚本
按照江苏师范大学科文学院模板格式生成
"""
from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os


class ReportGenerator:
    """课程报告生成器"""
    
    def __init__(self):
        self.doc = Document()
        self._setup_styles()
        self._setup_page()
    
    def _setup_page(self):
        """设置页面格式"""
        sections = self.doc.sections
        for section in sections:
            section.page_width = Cm(21)  # A4宽度
            section.page_height = Cm(29.7)  # A4高度
            section.left_margin = Cm(2.5)
            section.right_margin = Cm(2.5)
            section.top_margin = Cm(2.5)
            section.bottom_margin = Cm(2.5)
    
    def _setup_styles(self):
        """设置文档样式"""
        styles = self.doc.styles
        
        # 正文样式 - 宋体小四
        style_normal = styles['Normal']
        style_normal.font.name = '宋体'
        style_normal.font.size = Pt(12)  # 小四
        style_normal._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        style_normal.paragraph_format.first_line_indent = Cm(0.74)  # 首行缩进2字符
        style_normal.paragraph_format.line_spacing = 1.5
    
    def _set_run_font(self, run, font_name='宋体', font_size=12, bold=False):
        """设置文本字体"""
        run.font.name = font_name
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    
    def _add_paragraph_with_style(self, text, font_name='宋体', font_size=12, 
                                   bold=False, align=WD_ALIGN_PARAGRAPH.LEFT,
                                   space_before=0, space_after=0, first_indent=0):
        """添加带样式的段落"""
        para = self.doc.add_paragraph()
        para.alignment = align
        para.paragraph_format.space_before = Pt(space_before)
        para.paragraph_format.space_after = Pt(space_after)
        para.paragraph_format.first_line_indent = Cm(first_indent)
        para.paragraph_format.line_spacing = 1.5
        
        run = para.add_run(text)
        self._set_run_font(run, font_name, font_size, bold)
        return para
    
    def add_cover_page(self, title, author, major, grade, student_id, teacher):
        """添加封面页"""
        # 空行调整位置
        for _ in range(3):
            self.doc.add_paragraph()
        
        # 学校名称
        self._add_paragraph_with_style(
            '江苏师范大学科文学院', 
            font_name='华文行楷', font_size=26, bold=True,
            align=WD_ALIGN_PARAGRAPH.CENTER
        )
        
        self._add_paragraph_with_style(
            'JIANGSU NORMAL UNIVERSITY KEWEN COLLEGE',
            font_name='Times New Roman', font_size=12,
            align=WD_ALIGN_PARAGRAPH.CENTER
        )
        
        # 空行
        self.doc.add_paragraph()
        
        # 课程名称
        self._add_paragraph_with_style(
            '《云计算与大数据技术》',
            font_name='华文中宋', font_size=36, bold=True,
            align=WD_ALIGN_PARAGRAPH.CENTER
        )
        
        # 空行
        for _ in range(3):
            self.doc.add_paragraph()
        
        # 信息表格
        info_items = [
            ('题        目：', title),
            ('姓        名：', author),
            ('专        业：', major),
            ('年        级：', grade),
            ('学        号：', student_id),
            ('授  课  教  师：', teacher),
        ]
        
        for label, value in info_items:
            para = self.doc.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            run1 = para.add_run(label)
            self._set_run_font(run1, '宋体', 14, True)
            
            run2 = para.add_run(value)
            self._set_run_font(run2, '宋体', 14)
            run2.underline = True
        
        # 空行
        for _ in range(4):
            self.doc.add_paragraph()
        
        # 学院印制
        self._add_paragraph_with_style(
            '江苏师范大学科文学院印制',
            font_name='宋体', font_size=14,
            align=WD_ALIGN_PARAGRAPH.CENTER
        )
        
        # 分页
        self.doc.add_page_break()
    
    def add_abstract(self, abstract_text, keywords):
        """添加摘要页"""
        # 标题
        self._add_paragraph_with_style(
            '摘  要',
            font_name='黑体', font_size=16, bold=True,
            align=WD_ALIGN_PARAGRAPH.CENTER,
            space_before=12, space_after=12
        )
        
        # 摘要内容
        self._add_paragraph_with_style(
            abstract_text,
            font_name='宋体', font_size=12,
            first_indent=0.74
        )
        
        # 空行
        self.doc.add_paragraph()
        
        # 关键词
        para = self.doc.add_paragraph()
        run1 = para.add_run('关键词：')
        self._set_run_font(run1, '黑体', 12, True)
        run2 = para.add_run(keywords)
        self._set_run_font(run2, '宋体', 12)

        # 分页
        self.doc.add_page_break()

    def add_toc(self, toc_items=None):
        """添加手动目录页

        Args:
            toc_items: 目录项列表，每项为 (level, title, page) 元组
                       level: 0=摘要/目录, 1=一级标题, 2=二级标题
        """
        # 目录标题 - 黑体三号加粗居中
        para_title = self.doc.add_paragraph()
        para_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para_title.paragraph_format.space_before = Pt(0)
        para_title.paragraph_format.space_after = Pt(24)
        run = para_title.add_run('目  录')
        run.font.name = '黑体'
        run.font.size = Pt(16)  # 三号
        run.font.bold = True
        run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

        # 默认目录项（如果未提供）
        if toc_items is None:
            toc_items = [
                (0, '摘要', 'I'),
                (0, '目录', 'II'),
                (2, '1.1 研究背景与意义', '1'),
                (2, '1.2 本文研究内容', '1'),
                (2, '1.3 数据源分析与可行性', '2'),
                (2, '1.4 本章小结', '2'),
                (1, '2 相关理论与技术', '3'),
                (2, '2.1 网络爬虫技术', '3'),
                (2, '2.2 数据库存储技术', '3'),
                (2, '2.3 推荐算法理论', '4'),
                (2, '2.4 容器化技术', '4'),
                (2, '2.5 本章小结', '4'),
                (1, '3 项目需求分析与概要设计', '5'),
                (2, '3.1 需求分析', '5'),
                (2, '3.2 概要设计', '6'),
                (2, '3.3 本章小结', '7'),
                (1, '4 详细设计', '8'),
                (2, '4.1 数据爬取模块', '8'),
                (2, '4.2 数据存储模块', '9'),
                (2, '4.3 推荐引擎模块', '10'),
                (2, '4.4 可视化展示模块', '11'),
                (2, '4.5 容器化部署', '12'),
                (2, '4.6 本章小结', '12'),
                (1, '5 总结与展望', '13'),
                (1, '课程收获', '14'),
            ]

        # 添加每个目录项
        for level, title, page in toc_items:
            self._add_toc_entry(level, title, page)

        self.doc.add_page_break()

    def _add_toc_entry(self, level, title, page):
        """添加单个目录项

        Args:
            level: 0=摘要/目录, 1=一级标题, 2=二级标题
            title: 标题文本
            page: 页码
        """
        para = self.doc.add_paragraph()
        para.paragraph_format.first_line_indent = Cm(0)

        # 根据级别设置样式
        if level == 0:
            # 摘要/目录 - 宋体小四加粗
            is_bold = True
            left_indent = Cm(0)
            space_before = Pt(6)
            space_after = Pt(6)
        elif level == 1:
            # 一级标题 - 宋体小四加粗，段前0.5行，段后0.5行
            is_bold = True
            left_indent = Cm(0)
            space_before = Pt(6)  # 约0.5行
            space_after = Pt(6)
        else:
            # 二级标题 - 宋体小四，行距固定值20磅
            is_bold = False
            left_indent = Cm(0.5)  # 缩进
            space_before = Pt(0)
            space_after = Pt(0)

        para.paragraph_format.left_indent = left_indent
        para.paragraph_format.space_before = space_before
        para.paragraph_format.space_after = space_after

        # 设置制表位和前导符（虚线点）
        self._set_tab_stop_with_leader(para)

        # 添加标题文本
        run_title = para.add_run(title)
        run_title.font.name = '宋体'
        run_title.font.size = Pt(12)  # 小四
        run_title.font.bold = is_bold
        run_title._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

        # 添加制表符
        para.add_run('\t')

        # 添加页码
        run_page = para.add_run(page)
        run_page.font.name = 'Times New Roman'
        run_page.font.size = Pt(12)
        run_page.font.bold = is_bold

    def _set_tab_stop_with_leader(self, para):
        """设置制表位和前导符（虚线点）"""
        # 获取段落的pPr元素
        pPr = para._p.get_or_add_pPr()

        # 创建tabs元素
        tabs = OxmlElement('w:tabs')

        # 创建tab元素 - 右对齐，点前导符
        tab = OxmlElement('w:tab')
        tab.set(qn('w:val'), 'right')
        tab.set(qn('w:leader'), 'dot')  # 点前导符
        tab.set(qn('w:pos'), '8505')  # 位置约15cm（页面宽度21cm - 左右边距各2.5cm = 16cm，留1cm给页码）

        tabs.append(tab)
        pPr.append(tabs)

    def add_heading1(self, text):
        """添加一级标题 - 黑体小2号"""
        self.doc.add_paragraph()  # 上空一行
        para = self._add_paragraph_with_style(
            text,
            font_name='黑体', font_size=18, bold=True,
            align=WD_ALIGN_PARAGRAPH.LEFT,
            space_before=12, space_after=12,
            first_indent=0
        )
        para.style = self.doc.styles['Heading 1']
        para.runs[0].font.name = '黑体'
        para.runs[0]._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
        para.runs[0].font.size = Pt(18)
        para.runs[0].font.color.rgb = RGBColor(0, 0, 0)
        return para

    def add_heading2(self, text):
        """添加二级标题 - 黑体小3号"""
        para = self._add_paragraph_with_style(
            text,
            font_name='黑体', font_size=15, bold=True,
            align=WD_ALIGN_PARAGRAPH.LEFT,
            space_before=6, space_after=6,
            first_indent=0
        )
        para.style = self.doc.styles['Heading 2']
        para.runs[0].font.name = '黑体'
        para.runs[0]._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
        para.runs[0].font.size = Pt(15)
        para.runs[0].font.color.rgb = RGBColor(0, 0, 0)
        return para

    def add_heading3(self, text):
        """添加三级标题 - 黑体4号"""
        para = self._add_paragraph_with_style(
            text,
            font_name='黑体', font_size=14, bold=True,
            align=WD_ALIGN_PARAGRAPH.LEFT,
            space_before=3, space_after=3,
            first_indent=0
        )
        para.style = self.doc.styles['Heading 3']
        para.runs[0].font.name = '黑体'
        para.runs[0]._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
        para.runs[0].font.size = Pt(14)
        para.runs[0].font.color.rgb = RGBColor(0, 0, 0)
        return para

    def add_body_text(self, text):
        """添加正文 - 宋体小四，首行缩进2字符"""
        return self._add_paragraph_with_style(
            text,
            font_name='宋体', font_size=12,
            first_indent=0.74
        )

    def add_code_block(self, code):
        """添加代码块"""
        para = self.doc.add_paragraph()
        para.paragraph_format.first_line_indent = Cm(0)
        para.paragraph_format.left_indent = Cm(0.5)
        para.paragraph_format.space_before = Pt(6)
        para.paragraph_format.space_after = Pt(6)

        run = para.add_run(code)
        run.font.name = 'Consolas'
        run.font.size = Pt(10)
        run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        return para

    def add_figure(self, image_path, caption, fig_num):
        """添加图片和图注"""
        if os.path.exists(image_path):
            para = self.doc.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = para.add_run()
            run.add_picture(image_path, width=Inches(5))

        # 图注
        self._add_paragraph_with_style(
            f'图{fig_num} {caption}',
            font_name='宋体', font_size=10,
            align=WD_ALIGN_PARAGRAPH.CENTER,
            space_before=6, space_after=12,
            first_indent=0
        )

    def add_table(self, data, headers, caption, table_num):
        """添加表格"""
        self._add_paragraph_with_style(
            f'表{table_num} {caption}',
            font_name='宋体', font_size=10,
            align=WD_ALIGN_PARAGRAPH.CENTER,
            space_before=12, space_after=6,
            first_indent=0
        )

        table = self.doc.add_table(rows=len(data)+1, cols=len(headers))
        table.style = 'Table Grid'
        table.alignment = WD_TABLE_ALIGNMENT.CENTER

        for i, header in enumerate(headers):
            cell = table.rows[0].cells[i]
            cell.text = header
            for para in cell.paragraphs:
                for run in para.runs:
                    run.font.bold = True
                    run.font.size = Pt(10)

        for row_idx, row_data in enumerate(data):
            for col_idx, cell_text in enumerate(row_data):
                cell = table.rows[row_idx+1].cells[col_idx]
                cell.text = str(cell_text)
                for para in cell.paragraphs:
                    for run in para.runs:
                        run.font.size = Pt(10)

        self.doc.add_paragraph()

    def save(self, filename):
        """保存文档"""
        self.doc.save(filename)
        print(f'文档已保存: {filename}')


def generate_report():
    """生成课程报告"""
    report = ReportGenerator()

    # ===== 封面 =====
    report.add_cover_page(
        title='电商商品数据爬取与容器化智能推荐系统',
        author='',  # 请填写姓名
        major='',   # 请填写专业
        grade='',   # 请填写年级
        student_id='',  # 请填写学号
        teacher=''  # 请填写教师姓名
    )

    # ===== 摘要 =====
    abstract = '''随着电子商务的快速发展，海量商品数据的获取与分析成为实现智能推荐的关键。本项目设计并实现了一套基于容器化架构的电商智能推荐系统，主要包括数据爬取、数据存储、推荐引擎和可视化展示四大模块。系统采用undetected-chromedriver结合Selenium技术爬取京东平台数码产品数据，实现了反爬绑过与动态页面渲染；采用MySQL存储结构化商品数据，MongoDB存储非结构化商品详情；基于用户行为权重的协同过滤与内容推荐混合策略，实现商品-用户的精准匹配；前端使用React配合ECharts构建数据可视化大屏，直观展示商品分析结果。系统通过Docker和Docker Compose实现微服务容器化部署，具有良好的可扩展性和可移植性。实验结果表明，系统能够有效完成超过1000条商品数据的爬取、存储、分析与智能推荐。'''
    keywords = '数据爬取；智能推荐；容器化部署；协同过滤；数据可视化'
    report.add_abstract(abstract, keywords)

    # ===== 目录 =====
    report.add_toc()

    # ===== 第1章 绑论 =====
    report.add_heading1('1 绑论')

    report.add_heading2('1.1 研究背景与意义')
    report.add_body_text('随着互联网技术的飞速发展，电子商务平台已成为人们日常消费的重要渠道。京东、淘宝等大型电商平台每天产生数以亿计的商品数据和用户行为数据。如何从海量数据中挖掘有价值的信息，并为用户提供个性化的商品推荐服务，已成为电商领域的核心竞争力。')
    report.add_body_text('智能推荐系统通过分析用户的历史行为数据，预测用户可能感兴趣的商品，不仅能提升用户体验，还能有效提高商品转化率。然而，构建一个完整的智能推荐系统需要解决数据获取、数据存储、算法设计、系统部署等多方面的技术挑战。')
    report.add_body_text('本项目选择"电商商品数据爬取与容器化智能推荐系统"作为研究课题，旨在通过实践掌握云计算与大数据技术的核心知识，包括分布式爬虫、混合数据存储、推荐算法和容器化部署等关键技术。')

    report.add_heading2('1.2 本文研究内容')
    report.add_body_text('本项目采用分层架构设计，主要包括以下技术方案：')
    report.add_body_text('（1）数据采集层：使用Python + Selenium + undetected-chromedriver构建爬虫系统，爬取京东平台数码产品数据。')
    report.add_body_text('（2）数据存储层：采用MySQL存储结构化商品数据，MongoDB存储非结构化商品详情（图片、评论、规格参数等）。')
    report.add_body_text('（3）应用服务层：基于FastAPI框架构建RESTful API，实现商品查询、用户行为记录、智能推荐等功能。')
    report.add_body_text('（4）前端展示层：使用React + Ant Design + ECharts构建数据可视化大屏。')
    report.add_body_text('（5）容器化部署层：使用Docker + Docker Compose实现微服务编排与部署。')

    report.add_heading2('1.3 数据源分析与可行性')
    report.add_body_text('数据源选择：京东商城（www.jd.com）是国内领先的电商平台，具有丰富的商品数据和完善的评价体系，适合作为数据爬取目标。')
    report.add_body_text('数据类型分析：结构化数据包括商品ID、标题、价格、店铺名称、分类、销量、评论数、好评率等；非结构化数据包括商品描述、图片列表、规格参数、用户评论内容及评论图片等。')
    report.add_body_text('可行性分析：技术上，undetected-chromedriver能有效绑过京东的反爬机制；数据规模上，京东数码品类商品数量充足，可满足大于1000条数据需求；法律上，仅爬取公开展示的商品信息用于学术研究。')

    report.add_heading2('1.4 本章小结')
    report.add_body_text('本章介绍了项目的研究背景与意义，阐述了电商智能推荐系统在当前互联网环境下的重要性，明确了本项目的研究内容和技术路线，并对数据源进行了可行性分析。')

    # ===== 第2章 相关理论与技术 =====
    report.add_heading1('2 相关理论与技术')

    report.add_heading2('2.1 网络爬虫技术')
    report.add_body_text('网络爬虫是一种自动获取网页内容的程序，其工作原理是模拟浏览器发送HTTP请求，获取服务器返回的网页数据，再通过解析提取所需信息。')
    report.add_body_text('Selenium框架是一个Web自动化测试工具，能够模拟真实用户操作浏览器。其核心组件WebDriver提供了与浏览器交互的API，支持JavaScript渲染页面的数据获取。')
    report.add_body_text('undetected-chromedriver是一个专门用于绑过网站自动化检测的Chrome驱动封装库。它通过修改浏览器特征指纹、禁用WebDriver特征暴露等技术手段，有效规避反爬虫检测机制。')
    report.add_body_text('反爬策略应对包括：User-Agent轮换模拟不同浏览器访问、设置合理的请求间隔控制请求频率、Cookies管理保持登录状态、滚动加载处理懒加载页面的数据获取。')

    report.add_heading2('2.2 数据库存储技术')
    report.add_body_text('MySQL关系型数据库是最流行的开源关系型数据库，采用表格形式存储结构化数据。其特点包括支持SQL标准查询语言、支持事务处理保证数据一致性、支持索引优化提高查询效率，适合存储商品基础信息等结构化数据。')
    report.add_body_text('MongoDB文档型数据库是一种NoSQL数据库，以JSON格式存储文档数据。其特点包括灵活的文档结构支持嵌套数据、支持动态Schema便于存储异构数据，适合存储商品描述、评论、图片列表等非结构化数据。')

    report.add_heading2('2.3 推荐算法理论')
    report.add_body_text('协同过滤推荐基于用户行为数据，找出相似用户或相似物品进行推荐。基于用户的协同过滤找出与目标用户行为相似的用户群体，推荐这些用户喜欢的商品；基于物品的协同过滤根据用户历史交互的商品，推荐与这些商品相似的其他商品。')
    report.add_body_text('基于内容的推荐分析商品的属性特征（如分类、品牌、价格区间等），推荐与用户历史偏好相似的商品。混合推荐策略结合多种推荐算法的优点，通过加权融合或级联方式提高推荐准确率。')
    report.add_body_text('用户行为权重模型中，不同用户行为代表不同的兴趣强度，本项目定义行为权重如下：浏览（view）1.0、点击（click）2.0、加购物车（cart）3.0、收藏（like）3.5、购买（purchase）5.0。')

    report.add_heading2('2.4 容器化技术')
    report.add_body_text('Docker容器技术是一种轻量级的虚拟化技术，通过容器打包应用及其依赖环境，实现"一次构建，到处运行"。核心概念包括：镜像（Image）是应用的只读模板；容器（Container）是镜像的运行实例；Dockerfile定义镜像构建过程的脚本。')
    report.add_body_text('Docker Compose用于定义和运行多容器Docker应用的编排工具，通过YAML文件配置各服务的依赖关系、网络和存储。')

    report.add_heading2('2.5 本章小结')
    report.add_body_text('本章介绍了项目涉及的核心技术理论，包括网络爬虫与反爬策略、MySQL和MongoDB数据存储、协同过滤推荐算法以及Docker容器化部署技术，为后续系统设计与实现奠定了理论基础。')

    # 保存第一部分，继续第二部分
    report.save('课程报告.docx')
    print('第一部分生成完成，请运行 generate_report_part2() 继续生成')
    return report


if __name__ == '__main__':
    generate_report()
