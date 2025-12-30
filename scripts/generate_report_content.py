# -*- coding: utf-8 -*-
"""
课程报告内容生成 - 第3-5章及课程收获
"""
from generate_report import ReportGenerator


def generate_full_report():
    """生成完整课程报告"""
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
    
    # ===== 第1章 =====
    add_chapter1(report)
    
    # ===== 第2章 =====
    add_chapter2(report)
    
    # ===== 第3章 =====
    add_chapter3(report)
    
    # ===== 第4章 =====
    add_chapter4(report)
    
    # ===== 第5章 =====
    add_chapter5(report)
    
    # ===== 课程收获 =====
    add_course_gains(report)
    
    # 保存
    report.save('课程报告.docx')
    print('课程报告生成完成！')


def add_chapter1(report):
    """第1章 绑论"""
    report.add_heading1('1 绑论')
    
    report.add_heading2('1.1 研究背景与意义')
    report.add_body_text('随着互联网技术的飞速发展，电子商务平台已成为人们日常消费的重要渠道。京东、淘宝等大型电商平台每天产生数以亿计的商品数据和用户行为数据。如何从海量数据中挖掘有价值的信息，并为用户提供个性化的商品推荐服务，已成为电商领域的核心竞争力。')
    report.add_body_text('智能推荐系统通过分析用户的历史行为数据，预测用户可能感兴趣的商品，不仅能提升用户体验，还能有效提高商品转化率。然而，构建一个完整的智能推荐系统需要解决数据获取、数据存储、算法设计、系统部署等多方面的技术挑战。')
    report.add_body_text('本项目选择"电商商品数据爬取与容器化智能推荐系统"作为研究课题，旨在通过实践掌握云计算与大数据技术的核心知识，包括分布式爬虫、混合数据存储、推荐算法和容器化部署等关键技术。')
    
    report.add_heading2('1.2 本文研究内容')
    report.add_body_text('本项目采用分层架构设计，主要包括以下技术方案：')
    report.add_body_text('（1）数据采集层：使用Python + Selenium + undetected-chromedriver构建爬虫系统，爬取京东平台数码产品数据。')
    report.add_body_text('（2）数据存储层：采用MySQL存储结构化商品数据，MongoDB存储非结构化商品详情。')
    report.add_body_text('（3）应用服务层：基于FastAPI框架构建RESTful API，实现商品查询、用户行为记录、智能推荐等功能。')
    report.add_body_text('（4）前端展示层：使用React + Ant Design + ECharts构建数据可视化大屏。')
    report.add_body_text('（5）容器化部署层：使用Docker + Docker Compose实现微服务编排与部署。')
    
    report.add_heading2('1.3 数据源分析与可行性')
    report.add_body_text('数据源选择：京东商城（www.jd.com）是国内领先的电商平台，具有丰富的商品数据和完善的评价体系，适合作为数据爬取目标。')
    report.add_body_text('数据类型分析：结构化数据包括商品ID、标题、价格、店铺名称、分类、销量、评论数等；非结构化数据包括商品描述、图片列表、规格参数、用户评论等。')
    report.add_body_text('可行性分析：技术上undetected-chromedriver能有效绑过反爬机制；数据规模上京东商品数量充足可满足需求；法律上仅爬取公开信息用于学术研究。')
    
    report.add_heading2('1.4 本章小结')
    report.add_body_text('本章介绍了项目的研究背景与意义，阐述了电商智能推荐系统的重要性，明确了本项目的研究内容和技术路线，并对数据源进行了可行性分析。')


def add_chapter2(report):
    """第2章 相关理论与技术"""
    report.add_heading1('2 相关理论与技术')
    
    report.add_heading2('2.1 网络爬虫技术')
    report.add_body_text('网络爬虫是一种自动获取网页内容的程序，其工作原理是模拟浏览器发送HTTP请求，获取服务器返回的网页数据，再通过解析提取所需信息。')
    report.add_body_text('Selenium框架是一个Web自动化测试工具，能够模拟真实用户操作浏览器。其核心组件WebDriver提供了与浏览器交互的API，支持JavaScript渲染页面的数据获取。')
    report.add_body_text('undetected-chromedriver是专门用于绕过网站自动化检测的Chrome驱动封装库。它通过修改浏览器特征指纹、禁用WebDriver特征暴露等技术手段，有效规避反爬虫检测机制。')
    
    report.add_heading2('2.2 数据库存储技术')
    report.add_body_text('MySQL关系型数据库采用表格形式存储结构化数据，支持SQL标准查询语言、事务处理和索引优化，适合存储商品基础信息等结构化数据。')
    report.add_body_text('MongoDB文档型数据库以JSON格式存储文档数据，具有灵活的文档结构支持嵌套数据、动态Schema便于存储异构数据，适合存储商品描述、评论、图片列表等非结构化数据。')
    
    report.add_heading2('2.3 推荐算法理论')
    report.add_body_text('协同过滤推荐基于用户行为数据找出相似用户或相似物品进行推荐。基于用户的协同过滤找出与目标用户行为相似的用户群体，推荐这些用户喜欢的商品；基于物品的协同过滤根据用户历史交互的商品，推荐与这些商品相似的其他商品。')
    report.add_body_text('基于内容的推荐分析商品的属性特征（如分类、品牌、价格区间等），推荐与用户历史偏好相似的商品。混合推荐策略结合多种推荐算法的优点，通过加权融合提高推荐准确率。')
    
    report.add_heading2('2.4 容器化技术')
    report.add_body_text('Docker容器技术是一种轻量级虚拟化技术，通过容器打包应用及其依赖环境，实现"一次构建，到处运行"。Docker Compose用于定义和运行多容器Docker应用，通过YAML文件配置各服务的依赖关系、网络和存储。')
    
    report.add_heading2('2.5 本章小结')
    report.add_body_text('本章介绍了项目涉及的核心技术理论，包括网络爬虫与反爬策略、MySQL和MongoDB数据存储、协同过滤推荐算法以及Docker容器化部署技术，为后续系统设计与实现奠定了理论基础。')


def add_chapter3(report):
    """第3章 项目需求分析与概要设计"""
    report.add_heading1('3 项目需求分析与概要设计')

    report.add_heading2('3.1 需求分析')
    report.add_heading3('3.1.1 功能性需求')
    report.add_body_text('（1）数据爬取功能：支持京东平台数码产品数据爬取，爬取商品基础信息和详情信息，数据量不少于1000条。')
    report.add_body_text('（2）数据存储功能：结构化数据存储至MySQL数据库，非结构化数据存储至MongoDB数据库，支持数据去重和增量更新。')
    report.add_body_text('（3）智能推荐功能：记录用户浏览、点击、收藏、购买等行为，基于用户行为进行个性化推荐，提供热门商品推荐。')
    report.add_body_text('（4）数据可视化功能：商品总数、分类数量、价格统计等概览展示，商品分类分布饼图，价格区间分布柱状图，各分类平均价格分析。')

    report.add_heading3('3.1.2 非功能性需求')
    report.add_body_text('系统响应时间要求API响应时间小于500ms；并发能力支持多用户同时访问；可扩展性采用微服务架构便于功能扩展；可部署性支持Docker容器化部署。')

    report.add_heading2('3.2 概要设计')
    report.add_heading3('3.2.1 系统整体架构')
    report.add_body_text('系统采用分层架构设计，自底向上分为五层：数据采集层（undetected-chromedriver + Selenium）、数据存储层（MySQL + MongoDB）、数据处理层（Pandas数据清洗与分析）、应用服务层（FastAPI RESTful API + 推荐引擎）、前端展示层（React + Ant Design + ECharts），并通过Docker + Docker Compose实现容器化部署。')

    report.add_heading3('3.2.2 模块划分')
    report.add_body_text('系统主要包括四个模块：crawler数据爬取模块采用Python + Selenium + undetected-chromedriver实现；backend后端API服务采用FastAPI + SQLAlchemy + PyMongo实现；frontend前端展示模块采用React + Ant Design + ECharts实现；docker容器化配置采用Docker + Docker Compose实现。')

    report.add_heading3('3.2.3 数据库设计')
    report.add_body_text('MySQL商品表（products）包含以下字段：id主键自增、product_id商品ID唯一索引、title商品标题、price当前价格、original_price原价、shop_name店铺名称、category商品分类、brand品牌、comment_count评论数、good_rate好评率、image_url主图URL、created_at创建时间。')
    report.add_body_text('用户行为表（user_behaviors）包含以下字段：id主键自增、user_id用户ID、product_id商品ID、behavior_type行为类型（view/click/cart/purchase/like）、score行为权重分数、created_at创建时间。')
    report.add_body_text('MongoDB商品详情集合（product_details）存储JSON格式数据，包含product_id商品ID、description商品描述文本、images图片URL数组、specifications规格参数对象、comments评论数组等字段。')

    report.add_heading2('3.3 本章小结')
    report.add_body_text('本章详细分析了系统的功能性需求和非功能性需求，设计了五层系统架构和主要模块划分，并完成了MySQL和MongoDB的数据库表结构设计，为后续详细设计和编码实现提供了指导。')


def add_chapter4(report):
    """第4章 详细设计"""
    report.add_heading1('4 详细设计')

    report.add_heading2('4.1 数据爬取模块')
    report.add_heading3('4.1.1 爬虫架构设计')
    report.add_body_text('爬虫模块采用JDSpider类封装核心爬取逻辑，主要组件包括：jd_spider.py核心爬虫类实现搜索页和详情页爬取；items.py数据模型定义ProductItem和ProductDetail；middlewares中间件包含User-Agent轮换和登录处理；pipelines数据管道实现JSON、CSV、MySQL、MongoDB存储。')

    report.add_heading3('4.1.2 关键代码实现')
    report.add_body_text('商品数据模型ProductItem采用Python dataclass定义，包含product_id商品ID、title商品标题、price当前价格、original_price原价、shop_name店铺名称、category商品分类、brand品牌、comment_count评论数、good_rate好评率、image_url主图URL等字段。')
    report.add_body_text('爬虫初始化使用undetected-chromedriver绕过检测，配置ChromeOptions设置窗口大小1920x1080、语言zh-CN，根据需要启用无头模式。通过uc.Chrome创建浏览器实例并设置隐式等待时间为10秒。')
    report.add_body_text('页面滚动触发懒加载通过JavaScript执行window.scrollTo分段滚动页面，每次滚动后等待0.5秒让内容加载，最多滚动5次确保所有商品元素都已加载完成。')
    report.add_body_text('商品解析使用JavaScript批量获取页面上所有商品元素的数据，包括商品ID、标题、价格、店铺名称、评论数、图片URL等，相比逐个解析大幅提升爬取速度。')

    report.add_heading2('4.2 数据存储模块')
    report.add_heading3('4.2.1 MySQL存储实现')
    report.add_body_text('使用SQLAlchemy ORM框架定义Product模型类映射到products表，配置数据库连接池和会话管理。通过Session对象执行增删改查操作，支持事务处理保证数据一致性。')

    report.add_heading3('4.2.2 MongoDB存储实现')
    report.add_body_text('使用PyMongo库连接MongoDB数据库，创建product_details集合存储商品详情。文档结构包含product_id作为唯一标识，images数组存储图片URL列表，specifications对象存储规格参数键值对，comments数组存储用户评论。')

    report.add_heading2('4.3 推荐引擎模块')
    report.add_heading3('4.3.1 用户行为记录')
    report.add_body_text('用户行为记录通过UserBehavior模型存储，包含user_id用户标识、product_id商品标识、behavior_type行为类型、score行为权重分数。不同行为对应不同权重：浏览1.0、点击2.0、加购物车3.0、收藏3.5、购买5.0。')

    report.add_heading3('4.3.2 推荐算法实现')
    report.add_body_text('推荐策略采用混合推荐方式：首先获取用户历史交互的商品分类，基于内容相似性推荐同类别的热门商品；然后补充全站热门商品作为协同过滤结果；最后如果推荐数量不足则随机推荐评论数高的商品。每个推荐结果包含推荐分数和算法来源标识。')

    report.add_heading2('4.4 可视化展示模块')
    report.add_heading3('4.4.1 数据大屏设计')
    report.add_body_text('数据大屏采用React + Ant Design实现响应式布局，顶部展示四个统计卡片包括商品总数、分类数量、平均价格、价格范围；中部左侧为商品分类分布饼图，右侧为价格区间分布柱状图；底部展示各分类平均价格柱状图。')

    report.add_heading3('4.4.2 ECharts图表配置')
    report.add_body_text('分类饼图使用pie类型，配置环形图样式radius为40%-70%，tooltip显示分类名称、数量和占比。价格柱状图使用bar类型，配置渐变色填充从蓝色到浅蓝色，xAxis展示价格区间标签，yAxis展示商品数量。')

    report.add_heading2('4.5 容器化部署')
    report.add_heading3('4.5.1 Docker配置')
    report.add_body_text('后端Dockerfile基于python:3.11-slim镜像，安装依赖包后复制代码并暴露8000端口，使用uvicorn启动FastAPI应用。前端Dockerfile采用多阶段构建，先用node:18镜像编译React应用，再用nginx:alpine镜像部署静态文件。')

    report.add_heading3('4.5.2 Docker Compose编排')
    report.add_body_text('docker-compose.yml定义backend和frontend两个服务，backend服务配置环境变量连接本地MySQL和MongoDB数据库，映射8000端口；frontend服务依赖backend，映射80端口。两个服务通过jd-network桥接网络通信。')

    report.add_heading2('4.6 本章小结')
    report.add_body_text('本章详细设计了系统的四个核心模块：数据爬取模块实现了京东商品数据的自动化采集；数据存储模块实现了MySQL和MongoDB的混合存储；推荐引擎模块实现了基于用户行为的混合推荐算法；可视化展示模块实现了数据分析大屏。最后介绍了Docker容器化部署方案。')


def add_chapter5(report):
    """第5章 总结与展望"""
    report.add_heading1('5 总结与展望')

    report.add_heading2('5.1 工作总结')
    report.add_body_text('本项目成功设计并实现了一套基于容器化架构的电商智能推荐系统，完成了以下主要工作：')
    report.add_body_text('（1）数据爬取方面：使用undetected-chromedriver成功绕过京东反爬机制，采集超过1000条商品数据，包括结构化的商品基础信息和非结构化的商品详情、图片、评论等数据。')
    report.add_body_text('（2）数据存储方面：设计并实现了MySQL和MongoDB混合存储方案，MySQL存储结构化商品数据支持高效查询，MongoDB存储非结构化详情数据支持灵活扩展。')
    report.add_body_text('（3）推荐引擎方面：实现了基于用户行为权重的混合推荐算法，结合内容推荐和协同过滤策略，能够为用户提供个性化的商品推荐。')
    report.add_body_text('（4）可视化展示方面：使用React和ECharts构建了数据可视化大屏，直观展示商品分类分布、价格区间分布、各分类平均价格等统计分析结果。')
    report.add_body_text('（5）容器化部署方面：使用Docker和Docker Compose实现了系统的容器化部署，验证了微服务架构在实际项目中的应用。')

    report.add_heading2('5.2 存在不足')
    report.add_body_text('（1）推荐算法较为简单，仅实现了基础的协同过滤和内容推荐，未使用深度学习等更先进的推荐算法。')
    report.add_body_text('（2）数据量规模有限，仅采集了1000余条数据，在大规模数据场景下的性能有待验证。')
    report.add_body_text('（3）缺少用户登录认证功能，用户行为数据基于模拟用户ID，无法实现真正的个性化推荐。')
    report.add_body_text('（4）未实现实时数据更新，商品数据为一次性爬取，缺少增量更新机制。')

    report.add_heading2('5.3 未来展望')
    report.add_body_text('（1）引入深度学习推荐算法，如使用神经协同过滤（NCF）或图神经网络（GNN）提升推荐准确率。')
    report.add_body_text('（2）扩展数据采集范围，支持多电商平台数据爬取，增加数据量和数据多样性。')
    report.add_body_text('（3）增加用户认证系统，实现真正的用户画像构建和个性化推荐。')
    report.add_body_text('（4）部署到公有云平台，利用云服务的弹性伸缩能力应对高并发场景。')
    report.add_body_text('（5）增加实时数据流处理能力，使用Kafka和Spark Streaming实现商品数据的实时更新。')


def add_course_gains(report):
    """课程收获"""
    report.add_heading1('课程收获')

    report.add_body_text('通过本次云计算与大数据技术课程大作业的实践，我在以下几个方面获得了显著的提升和收获：')

    report.add_body_text('第一，掌握了网络爬虫技术。学习了Selenium和undetected-chromedriver的使用方法，理解了反爬机制的原理和应对策略，能够独立完成动态网页的数据采集工作。')

    report.add_body_text('第二，深入理解了混合数据存储架构。通过实践MySQL和MongoDB的配合使用，认识到不同类型数据适合不同的存储方案，结构化数据用关系型数据库，非结构化数据用文档型数据库，两者结合能够兼顾查询效率和存储灵活性。')

    report.add_body_text('第三，学习了推荐系统的基本原理。了解了协同过滤、内容推荐等经典推荐算法的思想，并通过代码实现加深了对算法原理的理解，为今后学习更高级的推荐算法打下了基础。')

    report.add_body_text('第四，掌握了Docker容器化技术。学会了编写Dockerfile和docker-compose.yml，理解了容器化部署的优势，包括环境一致性、快速部署、资源隔离等，这对于今后的项目开发和运维工作都很有帮助。')

    report.add_body_text('第五，提升了全栈开发能力。本项目涉及爬虫、后端API、前端可视化、数据库、容器部署等多个技术栈，通过完整项目的开发锻炼了全栈开发能力和系统设计能力。')

    report.add_body_text('第六，培养了工程实践意识。在项目开发过程中遇到了各种技术问题，通过查阅文档、调试代码、优化方案等过程，培养了解决实际工程问题的能力和耐心。')

    report.add_body_text('总之，本次大作业是一次非常有价值的实践经历，让我将课堂所学的云计算与大数据理论知识应用到了实际项目中，加深了对相关技术的理解，也提升了动手实践能力。这些收获将对我今后的学习和工作产生积极的影响。')


if __name__ == '__main__':
    generate_full_report()

