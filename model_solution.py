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