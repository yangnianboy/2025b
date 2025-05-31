---
math: true
---

<script>
window.MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']],
    displayMath: [['$$', '$$'], ['\\[', '\\]']],
    processEscapes: true,
    processEnvironments: true
  },
  options: {
    skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre']
  }
};
</script>
<script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>

<style>
.page-break {
    page-break-after: always;
}

.new-page {
    page-break-before: always;
}

/* 数学公式渲染优化 */
.MathJax_Display {
    text-align: center !important;
    margin: 1em 0 !important;
}

.MathJax {
    font-size: 100% !important;
}

/* 矩阵专用样式 */
.mjx-mtable {
    display: inline-table !important;
    vertical-align: middle !important;
    border-spacing: 0.5em 0.2em !important;
}

.mjx-mtr {
    display: table-row !important;
}

.mjx-mtd {
    display: table-cell !important;
    text-align: center !important;
    padding: 0.2em 0.5em !important;
}

/* 强制矩阵换行 */
.mjx-mrow {
    display: table-row !important;
}
</style>


# 基于层次分析法和效用函数的高考志愿选择数学模型

## 摘要

本文针对高考志愿选择问题，建立了一个综合考虑多种因素的数学模型。模型基于辽宁省2024年录取原则与投档规则，结合层次分析法(AHP)和效用函数理论，构建了一个科学、合理的志愿选择决策支持系统。研究选取了学校层次、专业水平、地理位置和就业前景四个核心因素，通过AHP方法确定各因素权重，并结合录取概率模型，为三名不同分数段的高中生提供了个性化的志愿推荐。该模型能够有效平衡院校质量与录取风险，为不同分数段的考生提供合理的志愿填报建议，具有较强的实用价值和推广意义。

**关键词**：高考志愿选择；层次分析法；效用函数；录取概率；决策支持

<div class="page-break"></div>

## 1. 问题重述

### 1.1 研究背景

高考志愿填报是考生和家长面临的重要决策问题，涉及因素复杂多样，包括考生分数、志愿选择、录取概率、院校招生计划、分数线变化等。合理的志愿选择不仅关系到考生能否被理想院校录取，还影响其未来的学习和职业发展。然而，由于信息不对称、决策经验不足等原因，考生和家长在志愿填报过程中往往面临困难，难以做出最优决策。

### 1.2 问题分析

根据题目要求，本研究需要基于辽宁省2024年录取原则与投档规则，为三名不同分数段的高中生提供合理的志愿选择建议。在考虑因素方面，题目列举了八个主要因素：学校层次、高校教育质量、专业水平、地理位置、学术实力、教学资源、师资力量和教师学历结构。本研究需要从中选择至少三个因素，并可添加其他必要因素，构建数学模型，实现普通类本科批的高考志愿选择。

### 1.3 研究目标

1. 建立一个综合考虑多种因素的高考志愿选择数学模型
2. 为三名分数相差至少50分的高中生提供合理的志愿填报建议
3. 分析不同分数段考生的志愿选择策略差异
4. 检验模型合理性

## 2. 模型假设

为了简化问题并使模型具有可操作性，本研究做出以下假设：

1. 考生理性决策，追求综合效用最大化,对所有可选专业均有兴趣，不考虑个人特殊偏好
2. 各评价指标之间相对独立，不存在显著的交互影响
3. 历史录取数据对未来具有一定预测性，院校录取分数线波动在可控范围内
4. 考生分数在高考中保持稳定，不考虑复查等因素导致的分数变化
5. 不考虑特殊类型招生（如艺术特长生、高水平运动员等）的影响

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
- 普通本科院校: 6分

#### 4.1.2 专业水平 (F2)

- 教育部学科评估A+级: 10分
- 教育部学科评估A级: 9分
- 教育部学科评估B+级: 8分
- 教育部学科评估B级: 7分
- 教育部学科评估C+级及以下: 5分

#### 4.1.3 地理位置 (F3)

- 一线城市: 10分
- 新一线城市: 8分
- 二线城市: 7分
- 三线及以下城市: 5分

#### 4.1.4 就业前景 (F4)

- 就业率90%以上: 10分
- 就业率80%-90%: 8分
- 就业率70%-80%: 7分
- 就业率70%以下: 5分

### 4.2 层次分析法(AHP)确定权重

#### 4.2.1 建立判断矩阵

层次分析法(AHP)是由美国运筹学家萨蒂(T.L.Saaty)于20世纪70年代提出的一种定性与定量相结合的系统化、层次化的分析方法。该方法特别适用于处理目标结构复杂且缺乏充分数据的决策问题。在本研究中，我们运用AHP方法来确定学校层次(F1)、专业水平(F2)、地理位置(F3)和就业前景(F4)四个评价因素的权重。

根据各因素之间的相对重要性和专家经验判断，构建4×4判断矩阵A：

$$
A = \begin{bmatrix}
1    & 2   & 3 & 2 \\
0.5  & 1   & 2 & 1 \\
0.33 & 0.5 & 1 & 0.5 \\
0.5  & 1   & 2 & 1
\end{bmatrix}
$$

判断矩阵构建说明：

判断矩阵采用1-9标度法，其中：

1表示两个因素同等重要
3表示一个因素比另一个因素稍微重要
5表示一个因素比另一个因素明显重要
7表示一个因素比另一个因素强烈重要
9表示一个因素比另一个因素极端重要
2,4,6,8为相邻判断的中值
具体判断依据：

学校层次(F1)的重要性分析：

相对专业水平(F2)：重要性为2，因为985/211等学校品牌对就业和深造具有显著优势
相对地理位置(F3)：重要性为3，因为学校声誉比地理位置对长远发展影响更大
相对就业前景(F4)：重要性为2，因为知名院校通常拥有更广阔的就业平台
专业水平(F2)的重要性分析：

相对地理位置(F3)：重要性为2，因为专业实力直接决定学习质量和学术发展
相对就业前景(F4)：重要性为1，两者同等重要且相互促进
地理位置(F3)的重要性分析：

相对就业前景(F4)：重要性为0.5，因为就业前景比地理位置更直接影响考生未来
矩阵性质验证：

对角线元素均为1（自身比较）
满足倒数关系：$a_{ij} = \frac{1}{a_{ji}}$
体现层次性：学校层次 > 专业水平 ≈ 就业前景 > 地理位置

#### 4.2.2 计算权重向量

通过计算，得到权重向量：
$$W = (0.42,0.23,0.12,0.23)^T$$

一致性比率CR: 0.004

权重结果解释：

学校层次权重最高(0.42)：反映了院校品牌和声誉在志愿选择中的核心地位
专业水平和就业前景权重相等(0.23)：体现了学术实力与职业发展的均衡考虑
地理位置权重最低(0.12)：表明地理因素虽有影响但属于次要考虑因素

由于 $CR = 0.004 < 0.1$，表明判断矩阵具有良好的一致性，权重计算结果可信度高，满足决策分析的要求。

### 4.3 院校综合评价模型

对于每所院校j，计算其综合评分 $S_j$：

$$S_j = w_1 \times F1_j + w_2 \times F2_j + w_3 \times F3_j + w_4 \times F4_j$$

### 4.4 录取概率模型

对于考生i和院校j，计算录取概率 $P_{ij}$：

$$P_{ij} = \frac{1}{2}\left(1 + \text{erf}\left(\frac{S_i - \bar{S_j}}{\sigma\sqrt{2}}\right)\right)$$

### 4.5 志愿优化模型

#### 4.5.1 效用函数

为了综合衡量院校质量与录取风险，本研究构建了效用函数来量化考生选择某院校的综合价值。对于考生i的志愿j，定义效用函数 $U_{ij}$：

$$U_{ij} = \alpha \times \frac{S_j}{10} + (1-\alpha) \times P_{ij}$$

效用函数各项含义：

院校质量项：$\alpha \times \frac{S_j}{10}$

$S_j$ 为院校j的综合评分（通过AHP方法计算得出）
除以10进行归一化处理，使其值域为[0,1]
$\alpha$ 为质量权重系数，反映考生对院校质量的重视程度
录取概率项：$(1-\alpha) \times P_{ij}$

$P_{ij}$ 为考生i被院校j录取的概率
$(1-\alpha)$ 为风险权重系数，反映考生对录取安全性的重视程度
权衡参数：$\alpha \in [0,1]$

$\alpha$ 值越大，越重视院校质量
$\alpha$ 值越小，越重视录取概率
不同分数段考生应采用不同的$\alpha$值
效用函数特点：

线性组合：采用加权线性组合的形式，简洁且易于理解
标准化处理：两项均在[0,1]区间内，具有可比性
个性化调节：通过调整$\alpha$参数，适应不同考生的风险偏好
单调性：院校质量越高或录取概率越大，效用值越高

#### 4.5.2 志愿组合优化

高考志愿填报本质上是一个组合优化问题。考生需要在有限的志愿数量约束下，选择能够最大化整体效用的院校组合。

优化目标：

对于考生i，求解最优志愿组合：

$$\max \sum_{j=1}^{k} U_{ij} \times X_{ij}$$

其中：

$k$ 为允许填报的志愿数量（如6个平行志愿）
$X_{ij}$ 为0-1决策变量，表示考生i是否选择院校j
约束条件：

志愿数量约束： $$\sum_{j=1}^{n} X_{ij} = k$$ 确保考生恰好选择k个志愿，充分利用志愿填报机会

决策变量约束： $$X_{ij} \in {0,1}$$ 每个院校要么选择（$X_{ij}=1$），要么不选择（$X_{ij}=0$）

### 4.6 三类考生的模型参数调整

#### 4.6.1 高分考生（640分）

- 重点关注学校层次和专业水平
- $\alpha = 0.7$（更注重院校质量）

#### 4.6.2 中等分数考生（590分）

- 平衡考虑各因素
- $\alpha = 0.5$（质量与风险平衡）

#### 4.6.3 较低分数考生（540分）

- 更关注录取概率和就业前景
- $\alpha = 0.3$（更注重录取风险）

## 5. 模型求解与结果分析

### 5.1 数据收集与处理

本研究收集了辽宁省20所高校的相关数据，包括学校层次、专业水平、地理位置、就业前景、历年平均分数线等信息。通过数据预处理，将分类变量转换为数值评分，为后续模型计算做准备。

### 5.2 高分考生（640分）志愿推荐结果

通过模型计算，高分考生（640分）的志愿推荐结果如下：

| 学校名称 | 综合评分 | 录取概率 | 效用值 |
|---------|---------|---------|--------|
| 东北大学 | 8.95 | 0.84 | 0.88 |
| 中国医科大学 | 8.57 | 0.95 | 0.88 |
| 大连理工大学 | 9.64 | 0.63 | 0.86 |
| 辽宁大学 | 7.88 | 1.00 | 0.85 |
| 大连海事大学 | 7.88 | 1.00 | 0.85 |
| 大连医科大学 | 7.50 | 1.00 | 0.82 |

**推荐策略分析：**

采用α=0.7的策略，重点关注院校综合实力和学术声誉,从顶尖985院校到稳妥211院校，形成良好的志愿梯度

**志愿填报建议：**

冲刺志愿：大连理工大学（综合评分最高的985院校）
适中志愿：东北大学、中国医科大学（效用值最优的组合）
保底志愿：辽宁大学、大连海事大学、大连医科大学（录取概率1.00）

分析：高分考生的推荐结果集中体现了"冲稳保"的科学填报策略。推荐院校以985/211高校和优质医科院校为主，充分利用了考生的分数优势。东北大学和中国医科大学以相同的效用值（0.88）并列榜首，体现了工科名校与医学特色院校的不同优势。整体推荐策略既保证了院校质量，又维持了合理的录取概率。

### 5.3 中等分数考生（590分）志愿推荐结果

中等分数考生（590分）的志愿推荐结果如下：

| 学校名称 | 综合评分 | 录取概率 | 效用值 |
|---------|---------|---------|--------|
| 大连工业大学 | 6.81 | 1.00 | 0.84 |
| 沈阳农业大学 | 6.58 | 1.00 | 0.83 |
| 沈阳航空航天大学 | 6.81 | 0.98 | 0.83 |
| 沈阳工业大学 | 6.58 | 1.00 | 0.83 |
| 辽宁师范大学 | 6.81 | 0.95 | 0.82 |
| 辽宁工程技术大学 | 6.34 | 1.00 | 0.82 |

**推荐策略分析：**

采用α=0.5的均衡参数，在院校质量与录取安全性之间寻求最佳平衡,推荐院校均具有鲜明的行业特色和专业优势,多数院校录取概率达到0.95以上，有效控制落榜风险

**志愿填报建议：**

冲刺志愿：沈阳航空航天大学、辽宁师范大学（特色鲜明，综合评分较高）
稳妥志愿：大连工业大学、沈阳农业大学、沈阳工业大学（录取概率极高）
保底志愿：辽宁工程技术大学（录取稳妥，工程技术特色明显）

分析：中等分数考生的推荐体现了稳健务实的填报理念。推荐院校虽为普通本科层次，但在各自专业领域具有较强实力和良好声誉。大连工业大学凭借综合实力和地理优势位列首位，航空航天、师范、农业等特色院校也展现了良好的发展前景。整体策略实现了风险与收益的最优配置。

### 5.4 较低分数考生（540分）志愿推荐结果

较低分数考生（540分）的志愿推荐结果如下：

|学校名称 | 综合评分 | 录取概率 | 效用值 |
|-------|----------|---------|--------|
| 辽宁科技大学 | 5.88 | 0.91 | 0.81 |
| 大连海洋大学 | 6.12 | 0.84 | 0.77 |
| 沈阳化工大学 | 6.12 | 0.84 | 0.77 |
| 沈阳建筑大学 | 6.12 | 0.75 | 0.71 |
| 大连交通大学 | 6.12 | 0.75 | 0.71 |
| 沈阳农业大学 | 6.58 | 0.63 | 0.64 |

**推荐策略分析：**

采用α=0.3的保守策略，将录取安全性置于首要位置

**志愿填报建议：**

稳妥志愿：辽宁科技大学（录取概率最高，综合实力相对较强）
适中志愿：大连海洋大学、沈阳化工大学（录取概率适中）
冲刺志愿：沈阳农业大学（综合评分最高，但需承担一定风险）

分析：较低分数考生的推荐方案充分体现了"求稳为主，适度冲刺"的填报原则。虽然推荐院校的综合评分相对较低，但这些院校在特定专业领域具有一定优势，能够为考生提供良好的教育资源和就业保障。辽宁科技大学以最高的效用值（0.81）位居榜首，体现了在有限选择中寻求最优解的策略智慧。整体推荐方案有效降低了落榜风险，为考生升学提供了可靠保障。

## 6. 模型评价与改进

### 6.1 模型优点

1. **综合性**：模型综合考虑了学校层次、专业水平、地理位置和就业前景等多种因素，全面评价院校质量
2. **个性化**：针对不同分数段的考生，通过调整参数提供个性化的志愿推荐
3. **科学性**：采用层次分析法确定权重，使评价体系更加科学合理
4. **实用性**：模型结构清晰，计算简便，易于实际应用

### 6.2 模型局限性

1. **数据依赖**：模型效果受历史数据质量和完整性影响
2. **主观性**：判断矩阵的构建存在一定主观性
3. **静态性**：未考虑分数线动态变化的影响
4. **简化假设**：忽略了考生个人兴趣、专业特点等因素
5. **样本局限**：本研究仅选取了辽宁省部分高校作为样本，覆盖面有限

### 6.3 模型改进方向

1. **扩大数据样本**：增加更多高校和专业数据，提高模型覆盖面
2. **个性化参数**：根据考生个人兴趣和特长，调整评价指标权重
3. **多目标优化**：引入多目标规划方法，更全面地平衡多种决策目标

## 7. 结论

本研究针对高考志愿选择问题，建立了一个综合考虑学校层次、专业水平、地理位置和就业前景等多种因素的数学模型。通过层次分析法确定各因素权重，结合录取概率模型和效用函数理论，为三名不同分数段的高中生提供了个性化的志愿推荐。

研究结果表明，该模型能够有效平衡院校质量与录取风险，为不同分数段的考生提供合理的志愿填报建议。高分考生（640分）应优先考虑985/211高校；中等分数考生（590分）应平衡考虑院校质量和录取概率；较低分数考生（540分）则应更注重录取风险，选择与自身分数相匹配的院校。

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
import pandas as pd
import numpy as np
import math
import os

def load_data():
    """加载数据"""
    df = pd.read_csv('data/liaoning_universities.csv')
    return df


def ahp_weights(comparison_matrix):
    """层次分析法(AHP)计算权重"""
    n = len(comparison_matrix)
    eigenvalues, eigenvectors = np.linalg.eig(comparison_matrix)
    max_idx = np.argmax(eigenvalues)
    max_eigenvalue = eigenvalues[max_idx].real
    eigenvector = np.real(eigenvectors[:, max_idx])
    weights = eigenvector / np.sum(eigenvector)
    weights = np.round(weights, 2)
    
    ci = (max_eigenvalue - n) / (n - 1)
    ri_values = {1: 0, 2: 0, 3: 0.58, 4: 0.9, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45}
    ri = ri_values.get(n, 1.49)
    cr = ci / ri if ri != 0 else 0
    cr = round(cr, 3)
    
    return weights, cr

def preprocess_data(df):
    """数据预处理函数，转换学校层次、专业水平、地理位置和就业前景为评分"""
    processed_df = df.copy()
    
    def convert_level(level):
        if '985' in level and '211' in level:
            return 10  
        elif '211' in level:
            return 8   
        elif '双一流' in level:
            return 7   
        else:
            return 6
    
    processed_df['学校层次分'] = processed_df['学校层次'].apply(convert_level)
    level_map = {'A+': 10, 'A': 9, 'B+': 8, 'B': 7, 'C+': 5}
    processed_df['专业水平分'] = processed_df['专业水平'].map(level_map)
    
    def convert_location(location):
        if '北京' in location or '上海' in location or '广州' in location or '深圳' in location:
            return 10  # 一线城市
        elif '新一线' in location:
            return 8   # 新一线城市
        elif '二线' in location:
            return 7   # 二线城市
        else:
            return 5   # 三线及以下城市
    
    processed_df['地理位置分'] = processed_df['地理位置'].apply(convert_location)
    
    def convert_employment(rate):
        rate = float(rate.strip('%'))
        if rate >= 90:
            return 10
        elif 80 <= rate < 90:
            return 8
        elif 70 <= rate < 80:
            return 7
        else:
            return 5
    
    processed_df['就业前景分'] = processed_df['就业前景'].apply(convert_employment)
    
    return processed_df

def calculate_university_scores(df, weights):
    """计算大学综合评分"""
    scores_df = df.copy()
    
    scores_df['综合评分'] = (
        weights[0] * scores_df['学校层次分'] +
        weights[1] * scores_df['专业水平分'] +
        weights[2] * scores_df['地理位置分'] +
        weights[3] * scores_df['就业前景分']
    )
    scores_df['综合评分'] = scores_df['综合评分'].round(2)
    
    return scores_df


def calculate_admission_probability(student_score, university_score, sigma=15):
    """计算大学录取概率"""
    
    z_score = (student_score - university_score) / sigma
    probability = 0.5 * (1 + math.erf(z_score / math.sqrt(2)))  #正态分布模型
    
    # 概率限制在[0, 1]范围内
    probability = max(0, min(1, probability))
    return round(probability, 2)


def calculate_utility(university_score, admission_prob, alpha):
    """计算志愿效用值"""
    
    normalized_score = university_score / 10
    utility = alpha * normalized_score + (1 - alpha) * admission_prob
    return round(utility, 2)


def generate_recommendations(df, student_score, alpha, top_n=6):
    """生成志愿推荐"""
    recommendations = df.copy()
    
    recommendations['录取概率'] = recommendations['历年平均分数线'].apply(
        lambda x: calculate_admission_probability(student_score, x)
    )
    
    recommendations['效用值'] = recommendations.apply(
        lambda row: calculate_utility(row['综合评分'], row['录取概率'], alpha),
        axis=1
    )
    numeric_columns = ['综合评分', '录取概率', '效用值']
    for col in numeric_columns:
        if col in recommendations.columns:
            recommendations[col] = recommendations[col].round(2)
    
    recommendations = recommendations.sort_values(by='效用值', ascending=False)
    
    return recommendations.head(top_n)

def main():
    
    if not os.path.exists('results'):
        os.makedirs('results')
    
    
    df = load_data()
    
    comparison_matrix = np.array([
        [1, 2, 3, 2],
        [1/2, 1, 2, 1],
        [1/3, 1/2, 1, 1/2],
        [1/2, 1, 2, 1]
    ])
    
    weights, cr = ahp_weights(comparison_matrix)
    print(f"权重向量: {weights}")
    print(f"一致性比率CR: {cr}")
    
    
    processed_df = preprocess_data(df)
    
    scores_df = calculate_university_scores(processed_df, weights)
    
    high_score = 640   
    medium_score = 590 
    low_score = 540    
    
    high_recommendations = generate_recommendations(scores_df, high_score, alpha=0.7)
    medium_recommendations = generate_recommendations(scores_df, medium_score, alpha=0.5)
    low_recommendations = generate_recommendations(scores_df, low_score, alpha=0.3)
    
    print("\n高分考生推荐结果:")
    print(high_recommendations[['学校名称', '综合评分', '录取概率', '效用值']].to_string(index=False))
    
    print("\n中等分数考生推荐结果:")
    print(medium_recommendations[['学校名称', '综合评分', '录取概率', '效用值']].to_string(index=False))
    
    print("\n较低分数考生推荐结果:")
    print(low_recommendations[['学校名称', '综合评分', '录取概率', '效用值']].to_string(index=False))
    
    high_recommendations.to_csv('results/high_score_recommendations.csv', index=False, float_format='%.2f')
    medium_recommendations.to_csv('results/medium_score_recommendations.csv', index=False, float_format='%.2f')
    low_recommendations.to_csv('results/low_score_recommendations.csv', index=False, float_format='%.2f') 

if __name__ == "__main__":
    main()

#运行结果
# 权重向量: [0.42 0.23 0.12 0.23]
# 一致性比率CR: 0.004

# 高分考生推荐结果:
#   学校名称  综合评分  录取概率  效用值
#   东北大学  8.95  0.84 0.88
# 中国医科大学  8.57  0.95 0.88
# 大连理工大学  9.64  0.63 0.86
#   辽宁大学  7.88  1.00 0.85
# 大连海事大学  7.88  1.00 0.85
# 大连医科大学  7.50  1.00 0.82

# 中等分数考生推荐结果:
#     学校名称  综合评分  录取概率  效用值
#   大连工业大学  6.81  1.00 0.84
#   沈阳农业大学  6.58  1.00 0.83
# 沈阳航空航天大学  6.81  0.98 0.83
#   沈阳工业大学  6.58  1.00 0.83
#   辽宁师范大学  6.81  0.95 0.82
# 辽宁工程技术大学  6.34  1.00 0.82

# 较低分数考生推荐结果:
#   学校名称  综合评分  录取概率  效用值
# 辽宁科技大学  5.88  0.91 0.81
# 大连海洋大学  6.12  0.84 0.77
# 沈阳化工大学  6.12  0.84 0.77
# 沈阳建筑大学  6.12  0.75 0.71
# 大连交通大学  6.12  0.75 0.71
# 沈阳农业大学  6.58  0.63 0.64
```
