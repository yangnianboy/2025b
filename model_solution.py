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

# 可视化结果
def visualize_results(high_recommendations, medium_recommendations, low_recommendations):
    """
    可视化三名学生的志愿推荐结果
    
    参数:
    high_recommendations: 高分学生推荐结果
    medium_recommendations: 中等分数学生推荐结果
    low_recommendations: 较低分数学生推荐结果
    """
    # 设置图表风格
    sns.set(style="whitegrid")
    
    # 创建图表
    fig, axes = plt.subplots(3, 1, figsize=(12, 18))
    
    # 高分学生志愿可视化
    sns.barplot(x='学校名称', y='效用值', data=high_recommendations, ax=axes[0], palette='Blues_d')
    axes[0].set_title('高分学生(620分)志愿推荐', fontsize=14)
    axes[0].set_xlabel('学校名称', fontsize=12)
    axes[0].set_ylabel('效用值', fontsize=12)
    axes[0].tick_params(axis='x', rotation=45)
    
    # 中等分数学生志愿可视化
    sns.barplot(x='学校名称', y='效用值', data=medium_recommendations, ax=axes[1], palette='Greens_d')
    axes[1].set_title('中等分数学生(570分)志愿推荐', fontsize=14)
    axes[1].set_xlabel('学校名称', fontsize=12)
    axes[1].set_ylabel('效用值', fontsize=12)
    axes[1].tick_params(axis='x', rotation=45)
    
    # 较低分数学生志愿可视化
    sns.barplot(x='学校名称', y='效用值', data=low_recommendations, ax=axes[2], palette='Oranges_d')
    axes[2].set_title('较低分数学生(520分)志愿推荐', fontsize=14)
    axes[2].set_xlabel('学校名称', fontsize=12)
    axes[2].set_ylabel('效用值', fontsize=12)
    axes[2].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('results/recommendations_visualization.png', dpi=300)
    plt.close()
    
    # 创建录取概率与学校评分的散点图
    fig, axes = plt.subplots(3, 1, figsize=(12, 18))
    
    # 高分学生
    sns.scatterplot(x='录取概率', y='综合评分', size='效用值', hue='学校名称', 
                   data=high_recommendations, ax=axes[0], sizes=(50, 200))
    axes[0].set_title('高分学生(620分)志愿分析', fontsize=14)
    axes[0].set_xlabel('录取概率', fontsize=12)
    axes[0].set_ylabel('学校综合评分', fontsize=12)
    axes[0].legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    
    # 中等分数学生
    sns.scatterplot(x='录取概率', y='综合评分', size='效用值', hue='学校名称', 
                   data=medium_recommendations, ax=axes[1], sizes=(50, 200))
    axes[1].set_title('中等分数学生(570分)志愿分析', fontsize=14)
    axes[1].set_xlabel('录取概率', fontsize=12)
    axes[1].set_ylabel('学校综合评分', fontsize=12)
    axes[1].legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    
    # 较低分数学生
    sns.scatterplot(x='录取概率', y='综合评分', size='效用值', hue='学校名称', 
                   data=low_recommendations, ax=axes[2], sizes=(50, 200))
    axes[2].set_title('较低分数学生(520分)志愿分析', fontsize=14)
    axes[2].set_xlabel('录取概率', fontsize=12)
    axes[2].set_ylabel('学校综合评分', fontsize=12)
    axes[2].legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    
    plt.tight_layout()
    plt.savefig('results/probability_score_analysis.png', dpi=300)
    plt.close()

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
    
    # 可视化结果
    visualize_results(high_recommendations, medium_recommendations, low_recommendations)
    
    print("模型求解完成，结果已保存到results目录")

if __name__ == "__main__":
    main()
