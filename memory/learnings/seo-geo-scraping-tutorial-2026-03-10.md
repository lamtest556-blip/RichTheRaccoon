# SEO + Geo 数据抓取实战教程

**创建时间**: 2026-03-10 02:06 AM  
**工具**: Scrapling (官方 skill)  
**目标**: 学习 SEO 优化和地理位置数据采集

---

## 📚 课程大纲

### 第一部分：SEO 基础与数据抓取
1. 什么是 SEO（搜索引擎优化）
2. SEO 关键指标抓取
3. 竞争对手分析
4. 关键词排名监控

### 第二部分：Geo 数据采集
1. 地理位置数据结构
2. 本地 SEO 数据抓取
3. 地图数据提取
4. 区域化内容分析

### 第三部分：实战项目
1. 抓取搜索引擎结果页（SERP）
2. 分析网站 SEO 指标
3. 监控关键词排名
4. 采集本地商业数据

---

## 🎯 第一部分：SEO 基础

### 1.1 什么是 SEO？

**SEO (Search Engine Optimization)** = 让网站在搜索引擎中排名更高

**核心要素**：
| 要素 | 说明 | 权重 |
|------|------|------|
| **关键词** | 内容中使用的搜索词 | 25% |
| **外链** | 其他网站链接到你 | 25% |
| **内容质量** | 原创、有价值的内容 | 20% |
| **技术 SEO** | 网站速度、移动友好 | 15% |
| **用户体验** | 停留时间、跳出率 | 15% |

---

### 1.2 SEO 关键指标

**需要抓取的数据**：

```python
# SEO 指标清单
seo_metrics = {
    # 页面指标
    'title': '页面标题（<title>标签）',
    'meta_description': '元描述（<meta name="description">）',
    'h1_tags': 'H1 标题（主标题）',
    'h2_tags': 'H2 副标题',
    'word_count': '内容字数',
    
    # 链接指标
    'internal_links': '内部链接数量',
    'external_links': '外部链接数量',
    'backlinks': '反向链接（外链）',
    
    # 技术指标
    'page_speed': '页面加载速度',
    'mobile_friendly': '移动端友好',
    'ssl': 'HTTPS 证书',
    
    # 社交媒体
    'og_title': 'Open Graph 标题',
    'og_image': 'Open Graph 图片',
    'twitter_card': 'Twitter 卡片'
}
```

---

### 1.3 使用 Scrapling 抓取 SEO 数据

**示例 1：抓取页面 SEO 指标**

```python
from scrapling.fetchers import Fetcher

# 抓取页面
url = 'https://example.com'
page = Fetcher.fetch(url)

# 提取 SEO 关键信息
seo_data = {
    'url': url,
    'title': page.css('title::text').get(),
    'meta_description': page.css('meta[name="description"]::attr(content)').get(),
    'h1': page.css('h1::text').getall(),
    'h2': page.css('h2::text').getall(),
    'word_count': len(page.get_text().split()),
    
    # 链接统计
    'internal_links': len(page.css('a[href^="/"]')),
    'external_links': len(page.css('a[href^="http"]')),
    
    # 图片
    'images': len(page.css('img')),
    'images_with_alt': len(page.css('img[alt]')),
    
    # 社交媒体标签
    'og_title': page.css('meta[property="og:title"]::attr(content)').get(),
    'og_image': page.css('meta[property="og:image"]::attr(content)').get(),
}

# 打印结果
for key, value in seo_data.items():
    print(f"{key}: {value}")
```

---

### 1.4 实战：分析竞争对手

**任务**：分析 3 个竞争对手网站的 SEO 指标

```python
from scrapling.fetchers import Fetcher
import pandas as pd

competitors = [
    'https://competitor1.com',
    'https://competitor2.com',
    'https://competitor3.com'
]

results = []

for url in competitors:
    try:
        page = Fetcher.fetch(url)
        
        data = {
            'website': url,
            'title': page.css('title::text').get(),
            'title_length': len(page.css('title::text').get() or ''),
            'meta_desc': page.css('meta[name="description"]::attr(content)').get(),
            'h1_count': len(page.css('h1')),
            'h2_count': len(page.css('h2')),
            'word_count': len(page.get_text().split()),
            'internal_links': len(page.css('a[href^="/"]')),
            'external_links': len(page.css('a[href^="http"]')),
        }
        
        results.append(data)
        print(f"✅ 分析完成：{url}")
        
    except Exception as e:
        print(f"❌ 失败：{url} - {e}")

# 创建对比表
df = pd.DataFrame(results)
print("\n📊 竞争对手分析:")
print(df.to_string(index=False))
```

**输出示例**：
```
📊 竞争对手分析:
                    website              title  title_length  h1_count  word_count  internal_links
https://competitor1.com   Best Product Co           35         1        1250         45
https://competitor2.com   Top Quality Inc           42         2        2100         67
https://competitor3.com   Leader Corp               28         1         890         32
```

---

## 🌍 第二部分：Geo 数据采集

### 2.1 什么是 Geo 数据？

**Geo 数据 = 地理位置相关的数据**

**常见类型**：
| 类型 | 示例 | 用途 |
|------|------|------|
| **地址** | 北京市朝阳区 xx 路 | 本地 SEO |
| **坐标** | 纬度 39.9042, 经度 116.4074 | 地图应用 |
| **行政区划** | 国家/省/市/区 | 区域分析 |
| **POI** | 商店、餐厅、景点 | 商业分析 |
| **时区** | Asia/Shanghai | 时间显示 |

---

### 2.2 本地 SEO 数据抓取

**任务**：抓取本地商家信息

```python
from scrapling.fetchers import StealthyFetcher

# 使用 StealthyFetcher 绕过反爬
page = StealthyFetcher.fetch(
    'https://www.yelp.com/search?find_desc=restaurants&find_loc=Beijing',
    headless=True
)

# 提取商家信息
businesses = []

for biz in page.css('.business-listing'):
    info = {
        'name': biz.css('.business-name::text').get(),
        'rating': biz.css('.rating::text').get(),
        'review_count': biz.css('.review-count::text').get(),
        'address': biz.css('.address::text').get(),
        'phone': biz.css('.phone::text').get(),
        'category': biz.css('.category::text').getall(),
        'price_range': biz.css('.price-range::text').get(),
    }
    businesses.append(info)

print(f"找到 {len(businesses)} 家商家")
```

---

### 2.3 抓取搜索引擎结果页（SERP）

**任务**：监控关键词排名

```python
from scrapling.fetchers import StealthyFetcher
import urllib.parse

def search_google(keyword, location='China'):
    """
    抓取 Google 搜索结果
    
    注意：实际使用需要考虑：
    1. Google 的反爬机制
    2. 使用代理 IP
    3. 遵守 robots.txt
    """
    
    # 构建搜索 URL
    query = urllib.parse.quote_plus(keyword)
    url = f'https://www.google.com/search?q={query}&gl={location.lower()}'
    
    # 使用 stealthy-fetch 绕过反爬
    page = StealthyFetcher.fetch(
        url,
        headless=True,
        user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    )
    
    # 提取搜索结果
    results = []
    
    for result in page.css('.g'):
        item = {
            'title': result.css('h3::text').get(),
            'url': result.css('a::attr(href)').get(),
            'snippet': result.css('.VwiC3b::text').get(),
            'position': len(results) + 1
        }
        results.append(item)
    
    return results

# 使用示例
keyword = 'quantitative trading'
serp_results = search_google(keyword)

print(f"\n🔍 关键词：'{keyword}' 的搜索结果:")
for result in serp_results[:5]:  # 显示前 5 个
    print(f"{result['position']}. {result['title']}")
    print(f"   URL: {result['url']}")
    print()
```

---

### 2.4 实战：监控品牌关键词排名

**任务**：每天监控品牌词在 Google 的排名

```python
from scrapling.fetchers import StealthyFetcher
import json
from datetime import datetime

def track_keyword_rankings(keywords, brand_domain):
    """
    监控关键词排名
    
    参数:
    - keywords: 要监控的关键词列表
    - brand_domain: 品牌域名（用于判断是否出现在结果中）
    """
    
    rankings = {}
    
    for keyword in keywords:
        results = search_google(keyword)
        
        # 查找品牌域名在第几位
        brand_position = None
        for i, result in enumerate(results, 1):
            if result['url'] and brand_domain in result['url']:
                brand_position = i
                break
        
        rankings[keyword] = {
            'position': brand_position,
            'top_3_competitors': [
                {'pos': r['position'], 'url': r['url']}
                for r in results[:3]
            ] if not brand_position else []
        }
        
        print(f"📊 {keyword}: 排名 #{brand_position or '未进前 100'}")
    
    # 保存结果
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    data = {
        'timestamp': timestamp,
        'rankings': rankings
    }
    
    with open(f'rankings_{timestamp}.json', 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    return rankings

# 使用示例
keywords_to_track = [
    'quantitative trading platform',
    'crypto trading bot',
    'algorithmic trading China',
    'OKX trading strategy'
]

track_keyword_rankings(keywords_to_track, brand_domain='yourbrand.com')
```

---

## 🛠️ 第三部分：实战项目

### 项目 1：SEO 审计工具

**功能**：自动分析网站 SEO 健康状况

```python
from scrapling.fetchers import Fetcher
from dataclasses import dataclass

@dataclass
class SEOAudit:
    """SEO 审计报告"""
    url: str
    score: int  # 0-100
    issues: list
    recommendations: list

def audit_website(url):
    """进行 SEO 审计"""
    
    page = Fetcher.fetch(url)
    
    issues = []
    recommendations = []
    score = 100
    
    # 1. 检查标题
    title = page.css('title::text').get()
    if not title:
        issues.append("❌ 缺少<title>标签")
        recommendations.append("✅ 添加描述性的页面标题")
        score -= 20
    elif len(title) < 30 or len(title) > 60:
        issues.append(f"⚠️ 标题长度不佳 ({len(title)}字符)")
        recommendations.append("✅ 标题保持在 30-60 字符")
        score -= 5
    
    # 2. 检查元描述
    meta_desc = page.css('meta[name="description"]::attr(content)').get()
    if not meta_desc:
        issues.append("❌ 缺少 meta description")
        recommendations.append("✅ 添加 150-160 字符的元描述")
        score -= 15
    elif len(meta_desc) < 120 or len(meta_desc) > 160:
        issues.append(f"⚠️ 元描述长度不佳 ({len(meta_desc)}字符)")
        score -= 5
    
    # 3. 检查 H1 标签
    h1_tags = page.css('h1')
    if len(h1_tags) == 0:
        issues.append("❌ 缺少 H1 标题")
        recommendations.append("✅ 每页只添加一个 H1 标题")
        score -= 15
    elif len(h1_tags) > 1:
        issues.append(f"⚠️ H1 标题过多 ({len(h1_tags)}个)")
        recommendations.append("✅ 每页只使用一个 H1")
        score -= 5
    
    # 4. 检查图片 ALT 属性
    images = page.css('img')
    images_without_alt = page.css('img:not([alt])')
    if len(images_without_alt) > 0:
        issues.append(f"⚠️ {len(images_without_alt)} 张图片缺少 ALT 属性")
        recommendations.append("✅ 为所有图片添加描述性 ALT 文本")
        score -= 10
    
    # 5. 检查内部链接
    internal_links = page.css('a[href^="/"]')
    if len(internal_links) < 5:
        issues.append(f"⚠️ 内部链接过少 ({len(internal_links)}个)")
        recommendations.append("✅ 添加更多内部链接（建议 5-20 个）")
        score -= 5
    
    # 6. 检查外部链接
    external_links = page.css('a[href^="http"]')
    if len(external_links) == 0:
        issues.append("⚠️ 没有外部链接")
        recommendations.append("✅ 添加相关的高质量外部链接")
        score -= 5
    
    # 生成报告
    return SEOAudit(
        url=url,
        score=max(0, score),
        issues=issues,
        recommendations=recommendations
    )

# 使用示例
audit = audit_website('https://example.com')

print(f"\n📊 SEO 审计报告")
print(f"网址：{audit.url}")
print(f"得分：{audit.score}/100")
print(f"\n问题:")
for issue in audit.issues:
    print(f"  {issue}")
print(f"\n建议:")
for rec in audit.recommendations:
    print(f"  {rec}")
```

---

### 项目 2：本地商家数据采集

**功能**：批量采集本地商家信息用于市场分析

```python
from scrapling.fetchers import StealthyFetcher
import csv

def scrape_local_businesses(city, category, max_pages=3):
    """
    抓取本地商家数据
    
    参数:
    - city: 城市名称
    - category: 商家类别
    - max_pages: 最多抓取页数
    """
    
    businesses = []
    
    for page_num in range(1, max_pages + 1):
        # 构建 URL（以 Yelp 为例）
        url = f'https://www.yelp.com/search?find_desc={category}&find_loc={city}&start={(page_num-1)*10}'
        
        print(f"🕷️ 抓取第 {page_num} 页...")
        
        page = StealthyFetcher.fetch(url, headless=True)
        
        for biz in page.css('.business-listing'):
            info = {
                'page': page_num,
                'name': biz.css('.business-name::text').get(default='').strip(),
                'rating': biz.css('.rating::text').get(default=''),
                'review_count': biz.css('.review-count::text').get(default=''),
                'address': biz.css('.address::text').get(default='').strip(),
                'phone': biz.css('.phone::text').get(default=''),
                'categories': ', '.join(biz.css('.category::text').getall()),
                'price_range': biz.css('.price-range::text').get(default=''),
                'website': biz.css('.website-link::attr(href)').get(default=''),
            }
            businesses.append(info)
        
        print(f"   找到 {len(businesses)} 家商家")
    
    # 保存到 CSV
    filename = f'{city}_{category}_businesses.csv'
    
    if businesses:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            fieldnames = businesses[0].keys()
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(businesses)
        
        print(f"\n✅ 数据已保存到：{filename}")
        print(f"   共 {len(businesses)} 条记录")
    
    return businesses

# 使用示例
scrape_local_businesses(
    city='Shanghai',
    category='coffee shops',
    max_pages=2
)
```

---

### 项目 3：关键词排名追踪系统

**功能**：每天自动监控关键词排名变化

```python
from scrapling.fetchers import StealthyFetcher
import json
import csv
from datetime import datetime
from pathlib import Path

class RankTracker:
    def __init__(self, brand_domain):
        self.brand_domain = brand_domain
        self.data_dir = Path('rank_tracking')
        self.data_dir.mkdir(exist_ok=True)
    
    def check_ranking(self, keyword, location='cn'):
        """检查单个关键词排名"""
        
        # 构建搜索 URL
        query = keyword.replace(' ', '+')
        url = f'https://www.google.com/search?q={query}&gl={location}'
        
        try:
            page = StealthyFetcher.fetch(url, headless=True)
            
            # 查找品牌排名
            position = None
            for i, result in enumerate(page.css('.g'), 1):
                url = result.css('a::attr(href)').get()
                if url and self.brand_domain in url:
                    position = i
                    break
            
            return {
                'keyword': keyword,
                'position': position,
                'timestamp': datetime.now().isoformat(),
                'top_competitor': self._get_top_competitor(page)
            }
        
        except Exception as e:
            return {
                'keyword': keyword,
                'position': None,
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    def _get_top_competitor(self, page):
        """获取排名第一的竞争对手"""
        result = page.css('.g').first
        if result:
            return {
                'title': result.css('h3::text').get(),
                'url': result.css('a::attr(href)').get()
            }
        return None
    
    def track_multiple(self, keywords):
        """批量追踪多个关键词"""
        
        print(f"\n🔍 开始追踪 {len(keywords)} 个关键词...")
        
        results = []
        for i, keyword in enumerate(keywords, 1):
            print(f"[{i}/{len(keywords)}] {keyword}")
            result = self.check_ranking(keyword)
            results.append(result)
            
            if result['position']:
                emoji = '🎉' if result['position'] <= 3 else '📊'
                print(f"   {emoji} 排名：#{result['position']}")
            else:
                print(f"   ❌ 未进前 100")
        
        # 保存到文件
        self._save_results(results)
        
        return results
    
    def _save_results(self, results):
        """保存结果到 CSV 和 JSON"""
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # CSV 格式
        csv_file = self.data_dir / f'rankings_{timestamp}.csv'
        with open(csv_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['keyword', 'position', 'timestamp', 'top_competitor'])
            writer.writeheader()
            writer.writerows(results)
        
        # JSON 格式
        json_file = self.data_dir / f'rankings_{timestamp}.json'
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"\n✅ 结果已保存到：{csv_file}")

# 使用示例
tracker = RankTracker(brand_domain='yourbrand.com')

keywords = [
    'quantitative trading',
    'crypto trading bot',
    'algorithmic trading',
    'OKX strategy',
    'Bitcoin trading China'
]

tracker.track_multiple(keywords)
```

---

## 📈 第四部分：数据分析与可视化

### 4.1 排名趋势分析

```python
import pandas as pd
import matplotlib.pyplot as plt

def analyze_ranking_trends(csv_folder='rank_tracking'):
    """分析排名趋势"""
    
    # 读取所有 CSV 文件
    all_data = []
    
    for file in Path(csv_folder).glob('rankings_*.csv'):
        df = pd.read_csv(file)
        df['date'] = pd.to_datetime(df['timestamp']).dt.date
        all_data.append(df)
    
    if not all_data:
        print("❌ 没有找到数据文件")
        return
    
    # 合并数据
    combined = pd.concat(all_data, ignore_index=True)
    
    # 按关键词分组分析
    for keyword in combined['keyword'].unique():
        keyword_data = combined[combined['keyword'] == keyword]
        
        plt.figure(figsize=(10, 6))
        plt.plot(keyword_data['date'], keyword_data['position'], marker='o')
        plt.gca().invert_yaxis()  # 排名数字越小越好
        plt.title(f'关键词排名趋势：{keyword}')
        plt.xlabel('日期')
        plt.ylabel('排名（数字越小越好）')
        plt.grid(True, alpha=0.3)
        plt.savefig(f'trend_{keyword.replace(" ", "_")}.png')
        print(f"📊 已保存趋势图：trend_{keyword.replace(' ', '_')}.png")

# 使用示例
analyze_ranking_trends()
```

---

## 🎓 课后作业

### 基础题
1. 使用 Scrapling 抓取一个网站的 SEO 指标（title, H1, meta description）
2. 分析 3 个竞争对手网站的 H1 标签使用情况
3. 抓取本地 10 家餐厅的信息（名称、评分、地址）

### 进阶题
4. 创建一个 SEO 审计工具，自动评分并给出建议
5. 监控 5 个关键词的 Google 排名，每天记录一次
6. 对比两个城市的商家数据，分析市场差异

### 实战题
7. 为你的项目网站做完整的 SEO 审计
8. 建立一个关键词排名监控系统，自动发送日报
9. 抓取竞争对手的外链数据，找出他们的流量来源

---

## 🦝 学习心得

**SEO 核心**：
- 关键词研究是基础
- 内容为王（高质量原创）
- 技术 SEO 是保障
- 外链是投票

**Geo 数据价值**：
- 本地 SEO 越来越重要
- 位置数据 = 商业机会
- 区域化内容更精准

**Scrapling 优势**：
- 绕过反爬（Cloudflare 等）
- 自适应解析（网站改版不用改代码）
- 简单易用

---

*教程完成时间：2026-03-10 02:15 AM*
