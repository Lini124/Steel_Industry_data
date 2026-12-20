
from flask import Flask, request, render_template_string
import pandas as pd
import joblib

app = Flask(__name__)

# Load the trained model
data = joblib.load('best_energy_consumption_model.pkl')

model = data['model']
columns = data['columns']
medians = data['medians']

# Create the prediction page
html = """
<h2>Steel Industry Energy Consumption Prediction</h2>

<form method="POST">

Lagging Reactive Power:
<input type="number" step="any" name="lagging" required><br><br>

Leading Reactive Power:
<input type="number" step="any" name="leading" required><br><br>

Lagging Power Factor:
<input type="number" step="any" name="lagging_pf" required><br><br>

Leading Power Factor:
<input type="number" step="any" name="leading_pf" required><br><br>

NSM:
<input type="number" name="nsm" required><br><br>

Week Status:
<select name="week_status">
<option value="Weekday">Weekday</option>
<option value="Weekend">Weekend</option>
</select><br><br>

Day of Week:
<select name="day_of_week">
{% for day in days %}
<option value="{{day}}">{{day}}</option>
{% endfor %}
</select><br><br>

Year:
<input type="number" name="year" required><br><br>

Month:
<input type="number" name="month" required><br><br>

Day:
<input type="number" name="day" required><br><br>

Hour:
<input type="number" name="hour" required><br><br>

<button type="submit">Predict</button>

</form>

<h3>{{ result }}</h3>
"""

@app.route('/', methods=['GET', 'POST'])
def home():

    result = ""

    if request.method == 'POST':

        input_data = pd.DataFrame([{
            'Lagging_Current_Reactive.Power_kVarh': float(request.form['lagging']),
            'Leading_Current_Reactive_Power_kVarh': float(request.form['leading']),
            'Lagging_Current_Power_Factor': float(request.form['lagging_pf']),
            'Leading_Current_Power_Factor': float(request.form['leading_pf']),
            'NSM': float(request.form['nsm']),
            'WeekStatus': request.form['week_status'],
            'Day_of_week': request.form['day_of_week'],
            'Year': int(request.form['year']),
            'Month': int(request.form['month']),
            'Day': int(request.form['day']),
            'Hour': int(request.form['hour'])
        }])

        input_data = pd.get_dummies(input_data)

        input_data = input_data.reindex(
            columns=columns, fill_value=0
        )

        input_data = input_data.fillna(medians)

        prediction = model.predict(input_data)[0]

        result = f"Predicted Energy Consumption: {prediction:.2f} kWh"

    return render_template_string(
        html,
        result=result,
        days=[
            'Monday', 'Tuesday', 'Wednesday',
            'Thursday', 'Friday', 'Saturday', 'Sunday'
        ]
    )


if __name__ == '__main__':
    app.run(debug=False, use_reloader=False)
