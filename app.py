from flask import Flask, render_template, request
from datetime import datetime, date
from dateutil.relativedelta import relativedelta

app = Flask(__name__)

zodiac_traits = {

    "Aries": "Confident, courageous, energetic",
    "Taurus": "Reliable, patient, practical",
    "Gemini": "Smart, curious, adaptable",
    "Cancer": "Emotional, caring, loyal",
    "Leo": "Bold, creative, passionate",
    "Virgo": "Organized, kind, hardworking",
    "Libra": "Balanced, social, peaceful",
    "Scorpio": "Powerful, brave, determined",
    "Sagittarius": "Optimistic, adventurous, honest",
    "Capricorn": "Disciplined, ambitious, responsible",
    "Aquarius": "Innovative, independent, intelligent",
    "Pisces": "Creative, compassionate, gentle"
}

def get_zodiac(day, month):

    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries"

    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus"

    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini"

    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer"

    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo"

    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo"

    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra"

    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio"

    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Sagittarius"

    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn"

    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius"

    else:
        return "Pisces"

@app.route('/', methods=['GET', 'POST'])
def home():

    result = None

    if request.method == 'POST':

        birthdate = request.form['birthdate']

        birth = datetime.strptime(birthdate, "%Y-%m-%d")
        now = datetime.now()

        difference = relativedelta(now, birth)

        total_seconds = int((now - birth).total_seconds())

        years = difference.years
        months = difference.months
        days = difference.days

        weeks = (now - birth).days // 7
        total_days = (now - birth).days
        hours = total_seconds // 3600
        minutes = total_seconds // 60

        next_birthday = datetime(now.year, birth.month, birth.day)

        if next_birthday < now:
            next_birthday = datetime(now.year + 1, birth.month, birth.day)

        days_remaining = (next_birthday - now).days

        zodiac = get_zodiac(birth.day, birth.month)

        traits = zodiac_traits[zodiac]

        result = {
            "years": years,
            "months": months,
            "weeks": weeks,
            "days": total_days,
            "hours": hours,
            "minutes": minutes,
            "seconds": total_seconds,
            "next_birthday": next_birthday.strftime("%d %B %Y"),
            "days_remaining": days_remaining,
            "zodiac": zodiac,
            "traits": traits
        }

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)