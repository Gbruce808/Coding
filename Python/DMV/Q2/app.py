import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px

# Load Dataset
# Encoding fix to avoid UnicodeDecodeError
df = pd.read_csv(
    r"C:\Users\Godfrey\Documents\Coding\Python\DMV\Q2\netflix_titles.csv",
    encoding='latin1'
)

# Clean data (remove missing years or types)
df = df.dropna(subset=['release_year', 'type'])


# Initialize the App
app = dash.Dash(__name__)
app.title = "Netflix Dashboard"

# App Layout
app.layout = html.Div([
    # Sidebar (left panel) with light grey background
    html.Div([
        html.H2("Netflix Dashboard", style={'textAlign': 'center'}),
        html.Hr(),

        html.Label("Select Year:"),
        dcc.Dropdown(
            id='year-filter',
            options=[{'label': str(year), 'value': year} for year in sorted(df['release_year'].unique())],
            placeholder="Select a release year",
            multi=False
        ),

        html.Br(),

        html.Label("Select Type:"),
        dcc.Dropdown(
            id='type-filter',
            options=[
                {'label': 'Movie', 'value': 'Movie'},
                {'label': 'TV Show', 'value': 'TV Show'}
            ],
            placeholder="Select content type",
            multi=False
        ),
    ],
    style={
        'padding': '20px',
        'width': '25%',
        'display': 'inline-block',
        'verticalAlign': 'top',
        'backgroundColor': '#d3d3d3',  # light grey
        'boxShadow': '2px 2px 5px lightgrey',
        'height': '100vh',
        'borderRadius': '10px'
    }),

    # Main Content Area with red background
    html.Div([
        html.H3("Netflix Titles Overview", style={'textAlign': 'center'}),
        html.Div(id='summary-text', style={'textAlign': 'center', 'marginBottom': '20px'}),
        dcc.Graph(id='type-distribution'),

        # --- Task 2.2 Visualizations ---
        dcc.Graph(id='genre-distribution'),
        dcc.Graph(id='release-timeline'),
        dcc.Graph(id='type-analysis'),
        dcc.Graph(id='duration-patterns'),
        dcc.Graph(id='geo-spread')
    ],
    style={'width': '70%', 'display': 'inline-block', 'padding': '20px', 'backgroundColor': 'red'})
])

# Callbacks for Interactivity
@app.callback(
    [Output('type-distribution', 'figure'),
     Output('summary-text', 'children'),
     Output('genre-distribution', 'figure'),
     Output('release-timeline', 'figure'),
     Output('type-analysis', 'figure'),
     Output('duration-patterns', 'figure'),
     Output('geo-spread', 'figure')],
    [Input('year-filter', 'value'),
     Input('type-filter', 'value')]
)
def update_dashboard(selected_year, selected_type):
    # Copy the dataset
    filtered_df = df.copy()

    # Apply filters if selected
    if selected_year:
        filtered_df = filtered_df[filtered_df['release_year'] == selected_year]

    if selected_type:
        filtered_df = filtered_df[filtered_df['type'] == selected_type]

    # If no data matches, handle gracefully
    if filtered_df.empty:
        empty_fig = px.bar(title="No data available for selected filters")
        return empty_fig, "No titles found for the selected filters.", empty_fig, empty_fig, empty_fig, empty_fig, empty_fig

    # Visualization: Number of titles by country
    country_data = filtered_df['country'].value_counts().head(10).reset_index()
    country_data.columns = ['Country', 'Number of Titles']

    fig = px.bar(
        country_data,
        x='Country', y='Number of Titles',
        title='Top 10 Countries by Netflix Titles',
        labels={'Country': 'Country', 'Number of Titles': 'Number of Titles'},
    )
    fig.update_layout(xaxis_tickangle=-45)

    # --- Task 2.2 Visualizations ---

    # 1. Content Distribution (Top 10 Genres)
    genres = filtered_df['listed_in'].dropna().str.split(',').explode().str.strip()
    genre_counts = genres.value_counts().head(10).reset_index()
    genre_counts.columns = ['Genre', 'Count']
    genre_fig = px.bar(genre_counts, x='Genre', y='Count',
                       title='Top 10 Genres on Netflix')

    # 2. Release Timeline (When content was added)
    filtered_df['date_added'] = pd.to_datetime(filtered_df['date_added'], errors='coerce')
    filtered_df['added_year'] = filtered_df['date_added'].dt.year
    timeline = filtered_df.dropna(subset=['added_year']).groupby('added_year').size().reset_index(name='Count')
    timeline_fig = px.line(timeline, x='added_year', y='Count', markers=True,
                           title='Content Added to Netflix Over Time')

    # 3. Type Analysis (Movies vs TV Shows)
    type_counts = filtered_df['type'].value_counts().reset_index()
    type_counts.columns = ['Type', 'Count']
    type_fig = px.pie(type_counts, values='Count', names='Type',
                      title='Movies vs TV Shows Distribution')

    # 4. Duration Patterns
    duration_df = filtered_df.copy()
    duration_df['duration_num'] = duration_df['duration'].str.extract(r'(\d+)').astype(float)  # raw string fixed
    duration_fig = px.scatter(duration_df, x='release_year', y='duration_num', color='type',
                              title='Duration Patterns by Year and Type',
                              labels={'release_year': 'Release Year', 'duration_num': 'Duration (minutes)'})

    # 5. Geographic Spread
    country_data_full = filtered_df['country'].value_counts().reset_index()
    country_data_full.columns = ['Country', 'Count']
    geo_fig = px.choropleth(
        country_data_full,
        locations='Country',
        locationmode='country names',
        color='Count',
        color_continuous_scale='Reds',
        title='Geographic Spread of Netflix Content'
    )

    # Summary text
    summary = f"Showing {len(filtered_df)} titles for {selected_type or 'All Types'} in {selected_year or 'All Years'}."

    return fig, summary, genre_fig, timeline_fig, type_fig, duration_fig, geo_fig

# Run the App
if __name__ == '__main__':
    app.run(debug=True)
