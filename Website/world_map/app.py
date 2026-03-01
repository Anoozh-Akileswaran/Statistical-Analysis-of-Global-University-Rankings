import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc

from sqlalchemy import create_engine, MetaData, Table
from sqlalchemy.exc import SQLAlchemyError

import sys
# Load the data
df = pd.read_csv('assets/countries.csv')
# Database connection configuration; CHANGE IF REQUIRED
DATABASE_URL = "empty"
try:
    DATABASE_URL = sys.argv[1]
except IndexError:
    print("Missing Database URL")
    sys.exit("Error message")
if DATABASE_URL == '':
    raise Exception("No Database")
    sys.exit("Error message")


seleced_item = 0
# Initialize SQLAlchemy engine
try:
    engine = create_engine(DATABASE_URL)
except SQLAlchemyError:
    print("Error in database setup, check Database URL")
    sys.exit("Error message")

years = []
for i in range(2003, 2024):
    years.append(i)

# Initialize the Dash app with Bootstrap theme
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# Layout of the app
app.layout = dbc.Container([
    html.Div(className='app-header', children=[
        html.H1("University Ranking", className='display-3')
    ]),
    dbc.Row([
        dbc.Col([
            dcc.Dropdown(
                id='metric-dropdown',
                options=years,
                value=' Choose a year',
                style={'width': '100%'}
            )
        ], width={'size': 6, 'offset': 3}, className='dropdown-container')
    ]),
    dbc.Row([
        dbc.Col(dcc.Graph(id='world-map'), width=12)
    ]),
    dbc.Row([
        dbc.Col([
            #html.Div(id='data-insights', className='data-insights'),
            html.Div(id='top-bottom-countries', className='top-bottom-countries')
        ], width=8),
        dbc.Col(html.Div(id='country-details', className='country-details'), width=4)
    ])
], fluid=True)

# Callback to update the map based on selected metric
'''
'''
@app.callback(
    Output('world-map', 'figure'),
    Input('metric-dropdown', 'value')
)
def update_map(selected_metric):
    ''''''
    fig = px.choropleth(
        df,
        locations="Country or region",
        locationmode='country names',
        hover_name="Country or region",
        color_continuous_scale=px.colors.sequential.Aggrnyl_r,
            title=f"Year chosen: {selected_metric}"
    )
    fig.update_layout(margin={"r":0,"t":40,"l":0,"b":0})
    return fig





# Callback to display top and bottom countries for the selected metric
@app.callback(
    Output('top-bottom-countries', 'children'),
    Input('metric-dropdown', 'value'),
Input('world-map', 'clickData'),
)
def update_top_bottom(selected_metric, clickData):
    details_ar = [html.H3('Academic Ranking')]
    details_twur = [html.H3("The World University Ranking")]

    if selected_metric != ' Choose a year' and selected_metric is not None:

        if clickData:
            country_name = clickData['points'][0]['location']
            tuples = get_universities_by_country(country_name, selected_metric)

            if int(selected_metric) > 2010 and int(selected_metric) < 2025:
                tuples2 = get_universities_by_country_twur(country_name, selected_metric)

                # Create table for Academic Ranking
                details_ar.append(
                    html.Table([
                        html.Thead(html.Tr([html.Th("Name"), html.Th("Time"), html.Th("Rank")])),
                        html.Tbody([
                            html.Tr([html.Td(t[0]), html.Td(t[1]), html.Td(t[2])]) for t in tuples
                        ])
                    ])
                )

                # Create table for The World University Ranking
                details_twur.append(
                    html.Table([
                        html.Thead(html.Tr([html.Th("Name"), html.Th("Time"), html.Th("Rank")])),
                        html.Tbody([
                            html.Tr([html.Td(t[0]), html.Td(t[1]), html.Td(t[2].replace('=', ''))]) for t in tuples2
                        ])
                    ])
                )

            else:
                details_ar.append(
                    html.Table([
                        html.Thead(html.Tr([html.Th("Name"), html.Th("Time"), html.Th("Rank")])),
                        html.Tbody([
                            html.Tr([html.Td(t[0]), html.Td(t[1]), html.Td(t[2])]) for t in tuples
                        ])
                    ])
                )
                details_twur.append(html.P('Only available between Period 2011 and 2023'))

            return html.Div([
                html.Div(details_ar, className='top-bottom-section'),
                html.Div(details_twur, className='top-bottom-section')
            ], className='top-bottom-container')

    else:
        details_ar.append("Choose a time")
        details_twur.append("Choose a time")
        return html.Div([
            html.Div(details_ar, className='top-bottom-section'),
            html.Div(details_twur, className='top-bottom-section')
        ], className='top-bottom-container')

# Callback to display country details on map click
@app.callback(
    Output('country-details', 'children'),
    Input('world-map', 'clickData'),
Input('metric-dropdown', 'value')
)
def display_country_details(clickData, selected_metric):
    print(selected_metric)
    if selected_metric != ' Choose a year' and selected_metric != None :
        if clickData:
            country_name = clickData['points'][0]['location']

            #country_data = df[df['Country or region'] == country_name]
            #tuples = get_universities_by_country(country_name)
            gdp = countries_gdp(country_name, selected_metric)
            unemployment = countries_unemployment_rate(country_name, selected_metric)
            inflation = countries_inflation(country_name, selected_metric)
            expediture = countries_expenditutre_eduction(country_name, selected_metric)
            if len(gdp) == 0:
                gdp = html.P(f"No results")
            else:
                gdp = html.P(f"GDP in millions (US Dollar):\n {float(gdp[0][2]) * (1/1000000) }")
            if len(unemployment) == 0:
                unemployment = html.P(f"No results")
            else:
                unemployment = html.P(f"Unemployment rate in percentage % of all the Labour force:\n {unemployment[0][2]}")
            if len(inflation) == 0:
                inflation = html.P(f"No results")
            else:
                inflation = html.P(f"Inflation rate in percentage %:\n {inflation[0][2]}")

            if len(expediture) == 0:
                expediture  = html.P(f"No results")
            else:
                expediture =  html.P(f"Government expenditure on Tertiary education in millions (US Dollar):\n  {expediture[0][2]}")


            details = [
                html.H3(f"Details for {country_name}"),
                gdp,
                unemployment,
                inflation,
                expediture
            ]



            return html.Div(details, className='country-details-section')

        return html.Div("Click on a country to see details.", className='country-details-section')
    else:
        details = [
            html.P("Choose a time")
        ]
        return html.Div(details, className='country-details-section')






# Database connection
def get_universities_by_country(country_name, time):


    with engine.connect() as connection:
        query = """
                       SELECT name, time, rank FROM additional_information WHERE region = %s AND time = %s;
                   """

        #connection.execute(query, (country_name, int(time)))
        results = connection.execute(query, (country_name, int(time)))
        connection.close()

        #print(results)
        return results

def get_universities_by_country_twur(country_name, time):

    if country_name == 'Russia':
        country_name = 'Russian Federation'

    with engine.connect() as connection:
        query = """
                       SELECT name, time, rank FROM "additional_information_theWorldUniversities" WHERE location = %s AND time = %s;
                   """

        #connection.execute(query, (country_name, int(time)))
        results = connection.execute(query, (country_name, int(time)))
        connection.close()
        #print(results)
        return results

def countries_gdp(country_name, time):
    query = """
                            SELECT unesco.country, unesco.Time,  unesco.value, unesco.Indicator  
                            FROM unesco
                            WHERE indicator = 'GDP (current US$)' AND unesco.country = %s 
                             AND unesco.Time = %s;
                        """


    with engine.connect() as connection:
        if 'Czech Republic' == country_name:
            country_name = 'Czechia'
        results = connection.execute(query, (country_name, int(time)))
        results = results.fetchall()
        connection.close()
        #print(results)
        return results




def countries_expenditutre_eduction(country_name, time):

    query = """
                           SELECT unesco.Time, unesco.country, unesco.value, unesco.Indicator
                           FROM unesco
                           WHERE indicator = 'Government expenditure on tertiary education, US$ (millions)'
                           AND unesco.country = %s
                           AND unesco.Time = %s;
                       """

    with engine.connect() as connection:
        if 'Czech Republic' == country_name:
            country_name = 'Czechia'
        results = connection.execute(query, (country_name, int(time)))
        results = results.fetchall()
        connection.close()
        #print(results)
        return results

def countries_unemployment_rate(country_name, time):
    query = """
                        SELECT "OECD".country, "OECD".time_period, "OBS_VALUE","OECD".indicator FROM "OECD"
                        WHERE "OECD".indicator = 'Unemployment rate'
                        AND "OECD".subject = 'Total'
                        AND "OECD".frequency = 'Annual'
                        AND "OECD".country = %s
                        AND "OECD".time_period = %s;
                        """

    with engine.connect() as connection:

        results = connection.execute(query, (country_name, str(time)))
        results = results.fetchall()  # Fetch all rows
        connection.close()
        #print(results)
        return results


def countries_inflation(country_name, time):
    query2 = """
                            SELECT "OECD".country, "OECD".time_period, "OBS_VALUE","OECD".indicator FROM "OECD"
                            WHERE "OECD".indicator = 'Inflation (CPI)'
                            AND "OECD".subject = 'Total'
                            AND "OECD".measure = 'Annual growth rate (%%)'
                            AND "OECD".frequency = 'Annual'
                            AND "OECD".country = %s
                            AND "OECD".time_period = %s;
                            """

    with engine.connect() as connection:
        results = connection.execute(query2, (country_name, str(time)))
        results = results.fetchall()  # Fetch all rows
        connection.close()
        #print(results)
        return results




# Run the app
if __name__ == '__main__':

    #"postgresql://demo2:mysecretpassword@localhost:54321/postgres"
    #DATABASE_URL = sys.argv[1]
    app.run_server(debug=True)
