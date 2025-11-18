import pandas as pd

import seaborn as sns
import numpy as np
from scipy import stats

dataset = pd.read_excel('C:/Users/Юля/Desktop/course 3/статистическая обработка информации/stat2.xlsx', index_col=0)
vvp = dataset['Валовой внутренний продукт на душу населения (в евро)']
br = dataset['Уровень безработицы (%)']
bednost = dataset['Риск бедности или социальной изоляции (%)']
inotur = dataset['Количество иностранных туристов']


stat_shapiro, p_shapiro = stats.shapiro(vvp)
print("------------ Валовой внутренний продукт на душу населения ---------------")
print(f"Статистика Шапиро-Уилка: {stat_shapiro:.4f}")
print(f"p-value: {p_shapiro:.4f}")
if p_shapiro > 0.05:
    print("Вывод: принимаем гипотезу H₀ - данные распределены нормально")
else:
    print("Вывод: отвергаем гипотезу H₀ - распределение отлично от нормального")

stat_shapiro, p_shapiro = stats.shapiro(br)
print("------------ Уровень безработицы ---------------")
print(f"Статистика Шапиро-Уилка: {stat_shapiro:.4f}")
print(f"p-value: {p_shapiro:.4f}")
if p_shapiro > 0.05:
    print("Вывод: принимаем гипотезу H₀ - данные распределены нормально")
else:
    print("Вывод: отвергаем гипотезу H₀ - распределение отлично от нормального")

stat_shapiro, p_shapiro = stats.shapiro(bednost)
print("------------ Риск бедности ---------------")
print(f"Статистика Шапиро-Уилка: {stat_shapiro:.4f}")
print(f"p-value: {p_shapiro:.4f}")
if p_shapiro > 0.05:
    print("Вывод: принимаем гипотезу H₀ - данные распределены нормально")
else:
    print("Вывод: отвергаем гипотезу H₀ - распределение отлично от нормального")


stat_shapiro, p_shapiro = stats.shapiro(inotur)
print("------------ Количество иностранных туристов ---------------")
print(f"Статистика Шапиро-Уилка: {stat_shapiro:.4f}")
print(f"p-value: {p_shapiro:.4f}")
if p_shapiro > 0.05:
    print("Вывод: принимаем гипотезу H₀ - данные распределены нормально")
else:
    print("Вывод: отвергаем гипотезу H₀ - распределение отлично от нормального")


corr_spearman, p_spearman = stats.spearmanr(vvp, bednost)

print(f"Коэффициент корреляции ρ: {corr_spearman:.4f}")
print(f"p-value: {p_spearman:.4f}")

if p_spearman <= 0.05:
    print("Результат: p-value ≤ 0.05")
    print("Вывод: Отвергаем H₀ - корреляция существует")
    if corr_spearman > 0:
        print("Интерпретация: Положительная связь - чем выше ВВП, тем больше риск бедности")
    else:
        print("Интерпретация: Отрицательная связь - чем выше ВВП, тем меньше риск бедности")
else:
    print("Результат: p-value > 0.05")
    print("Вывод: Принимаем H₀ - корреляция отсутствует")


corr_kendall, p_kendall = stats.kendalltau(br, inotur)

print(f"Коэффициент корреляции τ: {corr_kendall:.4f}")
print(f"p-value: {p_kendall:.4f}")

if p_kendall <= 0.05:
    print("Результат: p-value ≤ 0.05")
    print("Вывод: Отвергаем H₀ - корреляция существует")
    if corr_kendall > 0:
        print("Интерпретация: Положительная связь - чем больше иностранных туристов, тем выше уровень безработицы")
    else:
        print("Интерпретация: Отрицательная связь - чем больше иностранных туристов, тем ниже уровень безработицы")
else:
    print("Результат: p-value > 0.05")
    print("Вывод: Принимаем H₀ - корреляция отсутствует")


from scipy.stats import mannwhitneyu
# разделим регионы на две группы по медиане ВВП
median_gdp = dataset['Валовой внутренний продукт на душу населения (в евро)'].median()
high_gdp = dataset[dataset['Валовой внутренний продукт на душу населения (в евро)'] > median_gdp]
low_gdp = dataset[dataset['Валовой внутренний продукт на душу населения (в евро)'] <= median_gdp]

# критерий Манна-Уитни для уровня безработицы
unemployment_high = high_gdp['Уровень безработицы (%)']
unemployment_low = low_gdp['Уровень безработицы (%)']
statistic, p_value = mannwhitneyu(unemployment_high, unemployment_low, alternative='two-sided')

print(f"Критерий Манна-Уитни для уровня безработицы:")
print(f"U-статистика = {statistic:.4f}")
print(f"p-value = {p_value:.4f}")

if p_value <= 0.05:
    print("Результат: p-value ≤ 0.05")
    print("Вывод: Отвергаем H₀ - распределения различаются")

    if unemployment_high.median() > unemployment_low.median():
        print("Интерпретация: В регионах с высоким ВВП уровень безработицы выше")
    else:
        print("Интерпретация: В регионах с высоким ВВП уровень безработицы ниже")
else:
    print("Результат: p-value > 0.05")
    print("Вывод: Принимаем H₀ - распределения не различаются")