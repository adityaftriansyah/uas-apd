import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns


try:
    df = pd.read_csv('indonesian_crime_tweets_simulated.csv')
except FileNotFoundError:
    print("File tidak ditemukan.")
    exit()


crime_keywords = [
    "pencurian", "perampokan", "penipuan", "pembobolan", "kekerasan",
    "narkoba", "korupsi", "cyberbullying", "pelecehan", "begal",
    "pemerasan", "penculikan", "pembunuhan", "penggelapan", "penganiayaan",
    "perdagangan manusia", "perjudian", "pencemaran nama baik", "pembakaran", "pemalsuan",
    "terorisme", "penyelundupan", "penipuan online", "penyerangan", "kejahatan siber"
]

locations = [
    "Jakarta", "Surabaya", "Bandung", "Medan", "Semarang", "Makassar",
    "Palembang", "Tangerang", "Depok", "Bekasi", "Banyumas", "Purwokerto"
]

def get_category(text):
    text_lower = text.lower()
    for word in crime_keywords:
        if word in text_lower:
            return 'Kriminalitas'
    return 'Non-Kriminalitas'

def get_location(text):
    text_lower = text.lower()
    for loc in locations:
        if loc.lower() in text_lower:
            return loc
    return 'Lainnya'

df['category'] = df['text'].apply(get_category)
df['location'] = df['text'].apply(get_location)
df['created_at'] = pd.to_datetime(df['created_at'])

sns.set_style("whitegrid")
sns.set_context("notebook", font_scale=1.1)

fig, axs = plt.subplots(2, 2, figsize=(20, 16), layout='constrained')
fig.suptitle('Dashboard Analisis Tweet: Kriminalitas vs Non-Kriminalitas', fontsize=24, fontweight='bold')


category_counts = df['category'].value_counts()
colors = sns.color_palette('pastel')[0:2]
axs[0, 0].pie(category_counts, labels=category_counts.index, autopct='%1.1f%%', 
              startangle=140, colors=colors, explode=(0.03, 0), shadow=True)
axs[0, 0].set_title('Proporsi Tweet', fontsize=16, fontweight='bold')


df_loc = df[df['location'] != 'Lainnya']
loc_counts = df_loc['location'].value_counts().sort_values(ascending=False)
sns.barplot(x=loc_counts.values, y=loc_counts.index, ax=axs[0, 1], palette="viridis", orient='h')
axs[0, 1].set_title('Top Lokasi (Tanpa Lainnya)', fontsize=16, fontweight='bold')
axs[0, 1].set_xlabel('') 


daily_counts = df.resample('D', on='created_at').size()
axs[1, 0].plot(daily_counts.index, daily_counts.values, color='#f7b731', linewidth=2)
axs[1, 0].set_title('Tren Harian', fontsize=16, fontweight='bold')
axs[1, 0].set_ylabel('Volume')
axs[1, 0].xaxis.set_major_formatter(mdates.DateFormatter('%b'))


sns.scatterplot(data=df, x='retweet_count', y='favorite_count', hue='category',
                palette={'Kriminalitas': '#ff6b6b', 'Non-Kriminalitas': '#4ecdc4'},
                alpha=0.5, s=20, ax=axs[1, 1], edgecolor=None)
axs[1, 1].set_title('Korelasi Retweet vs Favorite', fontsize=16, fontweight='bold')
axs[1, 1].legend(loc='upper left', fontsize='small')

plt.savefig('Dashboard_Final.png', dpi=300)
plt.show()