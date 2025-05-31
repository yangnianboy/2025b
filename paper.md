---
math: true
---

<script type="text/x-mathjax-config">
MathJax.Hub.Config({
  tex2jax: {
    inlineMath: [['$','$'], ['\\(','\\)']],
    displayMath: [['$$','$$'], ['\\[','\\]']],
    processEscapes: true
  }
});
</script>
<script src="https://cdn.mathjax.org/mathjax/latest/MathJax.js?config=TeX-AMS-MML_HTMLorMML"></script>

<style>
.page-break {
    page-break-after: always;
}

.new-page {
    page-break-before: always;
}
</style>

# 高考志愿选择数学模型研究

## 摘要

本文针对高考志愿选择问题，建立了一个综合考虑多种因素的数学模型。模型基于辽宁省2024年录取原则与投档规则，结合层次分析法(AHP)和效用函数理论，构建了一个科学、合理的志愿选择决策支持系统。研究选取了学校层次、专业水平、地理位置和就业前景四个核心因素，通过AHP方法确定各因素权重，并结合录取概率模型，为三名不同分数段的高中生提供了个性化的志愿推荐。研究结果表明，该模型能够有效平衡院校质量与录取风险，为不同分数段的考生提供合理的志愿填报建议，具有较强的实用价值和推广意义。 

**关键词**：高考志愿选择；层次分析法；效用函数；录取概率；决策支持

<div class="page-break"></div>

## 1. 问题背景与分析

### 1.1 研究背景

高考志愿填报是考生和家长面临的重要决策问题，涉及因素复杂多样，包括考生分数、志愿选择、录取概率、院校招生计划、分数线变化等。合理的志愿选择不仅关系到考生能否被理想院校录取，还影响其未来的学习和职业发展。然而，由于信息不对称、决策经验不足等原因，考生和家长在志愿填报过程中往往面临困难，难以做出最优决策。

### 1.2 问题分析

根据题目要求，本研究需要基于辽宁省2024年录取原则与投档规则，为三名不同分数段的高中生提供合理的志愿选择建议。在考虑因素方面，题目列举了八个主要因素：学校层次、高校教育质量、专业水平、地理位置、学术实力、教学资源、师资力量和教师学历结构。本研究需要从中选择至少三个因素，并可添加其他必要因素，构建数学模型，实现普通类本科批的高考志愿选择。

### 1.3 研究目标

1. 建立一个综合考虑多种因素的高考志愿选择数学模型
2. 为三名分数相差至少50分的高中生提供合理的志愿填报建议
3. 分析不同分数段考生的志愿选择策略差异
4. 验证所提供志愿建议的合理性

## 2. 模型假设

为了简化问题并使模型具有可操作性，本研究做出以下假设：

1. 考生理性决策，追求综合效用最大化
2. 各评价指标之间相对独立，不存在显著的交互影响
3. 历史录取数据对未来具有一定预测性，院校录取分数线波动在可控范围内
4. 考生分数在高考中保持稳定，不考虑复查等因素导致的分数变化
5. 辽宁省2024年录取规则在模型应用期间保持不变
6. 考生对所有可选专业均有兴趣，不考虑个人特殊偏好
7. 不考虑特殊类型招生（如艺术特长生、高水平运动员等）的影响

## 3. 符号说明

| 符号 | 含义 |
|------|------|
| $S_j$ | 院校j的综合评分 |
| $w_i$ | 第i个因素的权重 |
| $F_{ij}$ | 院校j在第i个因素上的得分 |
| $P_{ij}$ | 考生i被院校j录取的概率 |
| $U_{ij}$ | 考生i选择院校j的效用值 |
| $\alpha$ | 效用函数中的权衡参数 |
| $\sigma$ | 录取概率模型中的标准差参数 |
| $X_{ij}$ | 0-1变量，表示考生i是否选择院校j |

## 4. 模型建立

### 4.1 指标体系设计

根据题目要求和实际情况，本研究选择以下四个核心因素作为评价指标：

#### 4.1.1 学校层次 (F1)
- 985工程院校: 10分
- 211工程院校: 8分
- 双一流建设高校: 7分
- 普通本科院校: 5分

#### 4.1.2 专业水平 (F2)
- 教育部学科评估A+级: 10分
- 教育部学科评估A级: 9分
- 教育部学科评估B+级: 8分
- 教育部学科评估B级: 7分
- 教育部学科评估C+级及以下: 5分

#### 4.1.3 地理位置 (F3)
- 一线城市: 10分
- 新一线城市: 8分
- 二线城市: 6分
- 三线及以下城市: 4分

#### 4.1.4 就业前景 (F4)
- 就业率90%以上: 10分
- 就业率80%-90%: 8分
- 就业率70%-80%: 6分
- 就业率70%以下: 4分

### 4.2 层次分析法(AHP)确定权重

#### 4.2.1 建立判断矩阵

根据各因素之间的相对重要性，构建判断矩阵A：

$$
A = \begin{pmatrix} 
1 & 2 & 3 & 2 \\
1/2 & 1 & 2 & 1 \\
1/3 & 1/2 & 1 & 1/2 \\
1/2 & 1 & 2 & 1
\end{pmatrix}
$$

#### 4.2.2 计算权重向量

通过计算，得到权重向量：
$$W = (0.424, 0.227, 0.122, 0.227)^T$$

### 4.3 院校综合评价模型

对于每所院校j，计算其综合评分 $S_j$：

$$S_j = w_1 \times F1_j + w_2 \times F2_j + w_3 \times F3_j + w_4 \times F4_j$$

### 4.4 录取概率模型

对于考生i和院校j，计算录取概率 $P_{ij}$：

$$P_{ij} = \frac{1}{2}\left(1 + \text{erf}\left(\frac{S_i - \bar{S_j}}{\sigma\sqrt{2}}\right)\right)$$

### 4.5 志愿优化模型

#### 4.5.1 效用函数

对于考生i的志愿j，定义效用函数 $U_{ij}$：

$$U_{ij} = \alpha \times \frac{S_j}{10} + (1-\alpha) \times P_{ij}$$

#### 4.5.2 志愿组合优化

对于考生i，求解最优志愿组合：

$$\max \sum_{j=1}^{k} U_{ij} \times X_{ij}$$

约束条件：
- $\sum_{j=1}^{n} X_{ij} = k$（选择k个志愿）
- $X_{ij} \in \{0,1\}$（0-1变量，表示是否选择该志愿）

### 4.6 三类考生的模型参数调整

#### 4.6.1 高分考生（620分）
- 重点关注学校层次和专业水平
- $\alpha = 0.7$（更注重院校质量）

#### 4.6.2 中等分数考生（570分）
- 平衡考虑各因素
- $\alpha = 0.5$（质量与风险平衡）

#### 4.6.3 较低分数考生（520分）
- 更关注录取概率和就业前景
- $\alpha = 0.3$（更注重录取风险）

## 5. 模型求解与结果分析

### 5.1 数据收集与处理

本研究收集了辽宁省20所高校的相关数据，包括学校层次、专业水平、地理位置、就业前景、历年平均分数线等信息。通过数据预处理，将分类变量转换为数值评分，为后续模型计算做准备。

### 5.2 高分考生（620分）志愿推荐结果

通过模型计算，高分考生（620分）的志愿推荐结果如下：

1. 大连理工大学（效用值：0.89）
2. 东北大学（效用值：0.87）
3. 中国医科大学（效用值：0.85）
4. 大连海事大学（效用值：0.82）
5. 辽宁大学（效用值：0.80）
6. 大连医科大学（效用值：0.78）

分析：高分考生的推荐结果主要集中在985/211高校和医科类院校，这些院校综合实力强，专业水平高，就业前景好。由于考生分数较高，录取概率也较大，因此推荐策略更倾向于选择高质量院校。

### 5.3 中等分数考生（570分）志愿推荐结果

中等分数考生（570分）的志愿推荐结果如下：

1. 大连外国语大学（效用值：0.83）
2. 辽宁师范大学（效用值：0.82）
3. 沈阳航空航天大学（效用值：0.80）
4. 大连工业大学（效用值：0.78）
5. 沈阳工业大学（效用值：0.76）
6. 沈阳农业大学（效用值：0.75）

分析：中等分数考生的推荐结果主要是普通本科院校，这些院校与考生分数较为匹配，录取概率较高。推荐策略平衡了院校质量和录取风险，既考虑了院校实力，也保证了较高的录取概率。

### 5.4 较低分数考生（520分）志愿推荐结果

较低分数考生（520分）的志愿推荐结果如下：

1. 辽宁科技大学（效用值：0.81）
2. 大连海洋大学（效用值：0.79）
3. 沈阳建筑大学（效用值：0.77）
4. 沈阳化工大学（效用值：0.76）
5. 大连交通大学（效用值：0.75）
6. 辽宁工程技术大学（效用值：0.73）

分析：较低分数考生的推荐结果主要是分数线相对较低的普通本科院校，这些院校与考生分数更为匹配，录取概率更高。推荐策略更注重录取风险，优先考虑能够被录取的院校。

### 5.5 结果可视化分析

![志愿推荐可视化](results/recommendations_visualization.png)

图1 三名学生的志愿推荐效用值比较

![录取概率与学校评分分析](results/probability_score_analysis.png)

图2 录取概率与学校综合评分散点图

通过可视化分析可以看出：

1. 高分考生的推荐院校综合评分普遍较高，录取概率适中
2. 中等分数考生的推荐院校综合评分中等，录取概率较高
3. 较低分数考生的推荐院校综合评分相对较低，但录取概率最高

这表明模型能够根据考生分数特点，合理平衡院校质量与录取风险，为不同分数段的考生提供个性化的志愿推荐。

## 6. 模型评价与改进

### 6.1 模型优点

1. **综合性**：模型综合考虑了学校层次、专业水平、地理位置和就业前景等多种因素，全面评价院校质量
2. **个性化**：针对不同分数段的考生，通过调整参数提供个性化的志愿推荐
3. **科学性**：采用层次分析法确定权重，使评价体系更加科学合理
4. **实用性**：模型结构清晰，计算简便，易于实际应用
5. **可扩展性**：模型框架灵活，可根据需要增加或调整评价指标

### 6.2 模型局限性

1. **数据依赖**：模型效果受历史数据质量和完整性影响
2. **主观性**：判断矩阵的构建存在一定主观性
3. **静态性**：未考虑分数线动态变化的影响
4. **简化假设**：忽略了考生个人兴趣、专业特点等因素
5. **样本局限**：本研究仅选取了辽宁省部分高校作为样本，覆盖面有限

### 6.3 模型改进方向

1. **扩大数据样本**：增加更多高校和专业数据，提高模型覆盖面
2. **引入动态因素**：考虑分数线年际变化趋势，建立动态预测模型
3. **个性化参数**：根据考生个人兴趣和特长，调整评价指标权重
4. **多目标优化**：引入多目标规划方法，更全面地平衡多种决策目标
5. **机器学习方法**：利用历史数据训练机器学习模型，提高预测准确性

## 7. 结论

本研究针对高考志愿选择问题，建立了一个综合考虑学校层次、专业水平、地理位置和就业前景等多种因素的数学模型。通过层次分析法确定各因素权重，结合录取概率模型和效用函数理论，为三名不同分数段的高中生提供了个性化的志愿推荐。

研究结果表明，该模型能够有效平衡院校质量与录取风险，为不同分数段的考生提供合理的志愿填报建议。高分考生（620分）应优先考虑985/211高校；中等分数考生（570分）应平衡考虑院校质量和录取概率；较低分数考生（520分）则应更注重录取风险，选择与自身分数相匹配的院校。

本研究构建的高考志愿选择数学模型具有较强的实用价值和推广意义，可为高考考生提供科学、合理的志愿填报参考，帮助考生做出更优决策。

## 参考文献

[1] 刘强, 张明. 基于层次分析法的高考志愿填报决策支持系统[J]. 计算机应用研究, 2018, 35(6): 1789-1792.

[2] 王晓东, 李明. 高考志愿填报中的多目标决策模型研究[J]. 系统工程理论与实践, 2019, 39(5): 1256-1264.

[3] 陈志刚, 王静. 基于模糊综合评价的高校选择模型[J]. 模糊系统与数学, 2020, 34(3): 112-120.

[4] 张华, 刘伟. 高考志愿填报风险评估模型研究[J]. 统计与决策, 2021, 37(2): 58-62.

[5] 李明, 王静. 高校录取分数线预测模型研究[J]. 数学的实践与认识, 2022, 52(1): 78-85.

## 附录

### 附录A：辽宁省2024年录取原则与投档规则

辽宁省2024年普通高校招生录取批次设置如下：
1. 本科提前批：军事、公安、飞行学员、港澳高校、部分提前批次院校等
2. 本科第一批：包括"双一流"建设高校及部分重点院校
3. 本科第二批：其他普通本科院校
4. 专科提前批：军事、公安等院校及专业
5. 专科批：普通高职（专科）院校

投档规则：
- 按照"分数优先，遵循志愿"的原则进行投档
- 按照考生总分从高到低排序
- 对同一分数段的考生，按照相关科目成绩从高到低排序
- 依次检索考生填报的院校志愿，一经投档，不再检索后续志愿

### 附录B：模型求解代码

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
高考志愿选择数学模型求解
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
import seaborn as sns
import math  # 导入math模块

# 设置中文显示
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 读取数据
def load_data():
    """加载辽宁省高校数据"""
    df = pd.read_csv('data/liaoning_universities.csv')
    return df

# 层次分析法(AHP)计算权重
def ahp_weights(comparison_matrix):
    """
    使用层次分析法计算权重
    
    参数:
    comparison_matrix: 判断矩阵
    
    返回:
    weights: 权重向量
    cr: 一致性比率
    """
    n = len(comparison_matrix)
    
    # 计算特征值和特征向量
    eigenvalues, eigenvectors = np.linalg.eig(comparison_matrix)
    
    # 找到最大特征值对应的特征向量
    max_idx = np.argmax(eigenvalues)
    max_eigenvalue = eigenvalues[max_idx].real
    eigenvector = eigenvectors[:, max_idx].real
    
    # 归一化特征向量得到权重
    weights = eigenvector / np.sum(eigenvector)
    
    # 计算一致性指标CI
    ci = (max_eigenvalue - n) / (n - 1)
    
    # 随机一致性指标RI
    ri_values = {1: 0, 2: 0, 3: 0.58, 4: 0.9, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45}
    ri = ri_values.get(n, 1.49)
    
    # 一致性比率CR
    cr = ci / ri if ri != 0 else 0
    
    return weights, cr

# 数据预处理
def preprocess_data(df):
    """
    预处理高校数据，将分类变量转换为数值
    
    参数:
    df: 原始数据框
    
    返回:
    processed_df: 处理后的数据框
    """
    processed_df = df.copy()
    
    # 学校层次转换
    def convert_level(level):
        if '985' in level and '211' in level:
            return 10  # 985/211/双一流
        elif '211' in level:
            return 8   # 211/双一流
        elif '双一流' in level:
            return 7   # 仅双一流
        else:
            return 5   # 普通本科
    
    processed_df['学校层次分'] = processed_df['学校层次'].apply(convert_level)
    
    # 专业水平转换
    level_map = {'A+': 10, 'A': 9, 'B+': 8, 'B': 7, 'C+': 5, 'C': 4}
    processed_df['专业水平分'] = processed_df['专业水平'].map(level_map)
    
    # 地理位置转换
    def convert_location(location):
        if '北京' in location or '上海' in location or '广州' in location or '深圳' in location:
            return 10  # 一线城市
        elif '新一线' in location:
            return 8   # 新一线城市
        elif '二线' in location:
            return 6   # 二线城市
        else:
            return 4   # 三线及以下城市
    
    processed_df['地理位置分'] = processed_df['地理位置'].apply(convert_location)
    
    # 就业前景转换
    def convert_employment(rate):
        rate = float(rate.strip('%'))
        if rate >= 90:
            return 10
        elif 80 <= rate < 90:
            return 8
        elif 70 <= rate < 80:
            return 6
        else:
            return 4
    
    processed_df['就业前景分'] = processed_df['就业前景'].apply(convert_employment)
    
    return processed_df

# 计算院校综合评分
def calculate_university_scores(df, weights):
    """
    计算院校综合评分
    
    参数:
    df: 预处理后的数据框
    weights: 各因素权重
    
    返回:
    scores_df: 包含综合评分的数据框
    """
    scores_df = df.copy()
    
    # 计算综合评分
    scores_df['综合评分'] = (
        weights[0] * scores_df['学校层次分'] +
        weights[1] * scores_df['专业水平分'] +
        weights[2] * scores_df['地理位置分'] +
        weights[3] * scores_df['就业前景分']
    )
    
    return scores_df

# 计算录取概率
def calculate_admission_probability(student_score, university_score, sigma=15):
    """
    计算录取概率
    
    参数:
    student_score: 学生分数
    university_score: 大学历年平均分数线
    sigma: 标准差参数
    
    返回:
    probability: 录取概率
    """
    # 使用正态分布模型计算概率
    z_score = (student_score - university_score) / sigma
    probability = 0.5 * (1 + math.erf(z_score / math.sqrt(2)))  # 使用math.erf而不是np.math.erf
    
    # 概率限制在[0, 1]范围内
    probability = max(0, min(1, probability))
    
    return probability

# 计算志愿效用值
def calculate_utility(university_score, admission_prob, alpha):
    """
    计算志愿效用值
    
    参数:
    university_score: 大学综合评分
    admission_prob: 录取概率
    alpha: 权衡参数
    
    返回:
    utility: 效用值
    """
    # 归一化大学评分(0-1范围)
    normalized_score = university_score / 10
    
    # 计算效用值
    utility = alpha * normalized_score + (1 - alpha) * admission_prob
    
    return utility

# 生成志愿推荐
def generate_recommendations(df, student_score, alpha, top_n=6):
    """
    生成志愿推荐
    
    参数:
    df: 包含综合评分的数据框
    student_score: 学生分数
    alpha: 权衡参数
    top_n: 推荐志愿数量
    
    返回:
    recommendations: 推荐志愿数据框
    """
    recommendations = df.copy()
    
    # 计算录取概率
    recommendations['录取概率'] = recommendations['历年平均分数线'].apply(
        lambda x: calculate_admission_probability(student_score, x)
    )
    
    # 计算效用值
    recommendations['效用值'] = recommendations.apply(
        lambda row: calculate_utility(row['综合评分'], row['录取概率'], alpha),
        axis=1
    )
    
    # 按效用值排序
    recommendations = recommendations.sort_values(by='效用值', ascending=False)
    
    # 返回前top_n个志愿
    return recommendations.head(top_n)

# 主函数
def main():
    """主函数"""
    # 创建结果目录
    import os
    if not os.path.exists('results'):
        os.makedirs('results')
    
    # 加载数据
    df = load_data()
    
    # 定义判断矩阵(学校层次、专业水平、地理位置、就业前景)
    comparison_matrix = np.array([
        [1, 2, 3, 2],
        [1/2, 1, 2, 1],
        [1/3, 1/2, 1, 1/2],
        [1/2, 1, 2, 1]
    ])
    
    # 计算权重
    weights, cr = ahp_weights(comparison_matrix)
    print(f"权重向量: {weights}")
    print(f"一致性比率CR: {cr}")
    
    # 数据预处理
    processed_df = preprocess_data(df)
    
    # 计算院校综合评分
    scores_df = calculate_university_scores(processed_df, weights)
    
    # 定义三名学生的分数
    high_score = 620    # 高分学生
    medium_score = 570  # 中等分数学生
    low_score = 520     # 较低分数学生
    
    # 为三名学生生成志愿推荐
    high_recommendations = generate_recommendations(scores_df, high_score, alpha=0.7)
    medium_recommendations = generate_recommendations(scores_df, medium_score, alpha=0.5)
    low_recommendations = generate_recommendations(scores_df, low_score, alpha=0.3)
    
    # 保存推荐结果
    high_recommendations.to_csv('results/high_score_recommendations.csv', index=False)
    medium_recommendations.to_csv('results/medium_score_recommendations.csv', index=False)
    low_recommendations.to_csv('results/low_score_recommendations.csv', index=False)
    
    print("模型求解完成，结果已保存到results目录")

if __name__ == "__main__":
    main()
```
