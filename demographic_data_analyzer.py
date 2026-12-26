
import pandas as pd


def calculate_demographic_data(print_data=True):

    # Read the census dataset
    df = pd.read_csv('adult.data.csv')

    # 1. Number of people represented by each race
    race_count = df['race'].value_counts()

    # 2. Average age of men
    average_age_men = round(
        df.loc[df['sex'] == 'Male', 'age'].mean(), 1
    )

    # 3. Percentage of people with a Bachelor's degree
    percentage_bachelors = round(
        (df['education'] == 'Bachelors').mean() * 100, 1
    )

    # 4. People with and without advanced education
    advanced_degrees = ['Bachelors', 'Masters', 'Doctorate']

    higher_education = df[
        df['education'].isin(advanced_degrees)
    ]

    lower_education = df[
        ~df['education'].isin(advanced_degrees)
    ]

    # Percentage earning more than 50K
    higher_education_rich = round(
        (higher_education['salary'] == '>50K').mean() * 100, 1
    )

    lower_education_rich = round(
        (lower_education['salary'] == '>50K').mean() * 100, 1
    )

    # 5. Minimum weekly working hours
    min_work_hours = df['hours-per-week'].min()

    # 6. Percentage of high earners working minimum hours
    min_workers = df[
        df['hours-per-week'] == min_work_hours
    ]

    num_min_workers = len(min_workers)

    rich_percentage = round(
        (min_workers['salary'] == '>50K').sum()
        / num_min_workers * 100, 1
    )

    # 7. Country with the highest percentage of high earners
    country_rich_percentage = (
        df.groupby('native-country')['salary']
        .apply(lambda salary: (salary == '>50K').mean() * 100)
    )

    highest_earning_country = country_rich_percentage.idxmax()

    highest_earning_country_percentage = round(
        country_rich_percentage.max(), 1
    )

    # 8. Most popular occupation among high earners in India
    top_IN_occupation = df.loc[
        (df['native-country'] == 'India') &
        (df['salary'] == '>50K'),
        'occupation'
    ].value_counts().idxmax()

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
            highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
