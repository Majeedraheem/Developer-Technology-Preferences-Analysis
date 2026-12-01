# IBM Data Analyst Capstone | Developer Technology Preferences

**MySQL led reported database use, while PostgreSQL led preferences for the following year.** I analyzed a historical subset of the Stack Overflow Developer Survey to see where developers’ technology preferences differed from what they already used.

[Current usage dashboard](Module%205%20Dashboard/Current%20Technology%20Usage_P.pdf) · [Future preferences dashboard](Module%205%20Dashboard/Future%20Technology%20Trend_P.pdf) · [Demographics dashboard](Module%205%20Dashboard/Demographics_P.pdf)

## Key findings

| Technology | Most reported current use | Most selected for the following year |
| --- | --- | --- |
| Programming language | JavaScript (8,687) | JavaScript (6,630) |
| Database | MySQL (5,469) | PostgreSQL (4,328) |
| Platform | Linux (5,811) | Linux (5,865), closely followed by Docker (5,804) |
| Web framework | jQuery (4,629) | React.js (4,714) |

Counts are distinct respondents per technology and survey field, verified against the [normalized survey CSV](Module%205%20Dashboard/m5_survey_data_technologies_normalised.csv). Respondents could select multiple technologies. The results describe the project's historical survey sample and its stated preferences.

**What the comparison shows:** MySQL led reported database use, while PostgreSQL led the desired database selections. A training team using this historical sample could use that difference to identify a topic for follow-up research.

## What I built

I cleaned survey data in Python, explored distributions and relationships using Python and SQL, and built three Cognos dashboard views covering current technology usage, future preferences, and respondent demographics.

## Dashboard screenshots

### Current technology usage

![Cognos dashboard for current technology usage](Images/Current_Technology.png)

The original dashboard export includes charts that appear to sum respondent IDs. Use the distinct-respondent counts above for the technology rankings.

### Future technology preferences

![Cognos dashboard for future technology preferences](Images/Future_Technology.jpg)

### Respondent demographics

![Cognos dashboard for survey respondent demographics](Images/Demographic.jpg)

## Project files

| Stage | What to open |
| --- | --- |
| Data collection exercises | [Job postings API notebook](Module%201%20Data%20Collection%20/Collecting_Jobs_data_Using_API-Questions.ipynb) and [web scraping notebook](Module%201%20Data%20Collection%20/Web-Scraping-Lab.ipynb) |
| Survey data preparation | [Data wrangling notebook](Module%202%20Data%20Wrangling%20/M2DataWrangling-lab.ipynb) |
| Exploratory analysis | [EDA notebook](Module%203%20ExploratoryDataAnalysis/M3ExploratoryDataAnalysis-lab.ipynb) |
| Data visualization | [Visualization notebook](Module%204%20Data%20Visualization%20/M4DataVisualization-lab.ipynb) |
| Presentation | [Original capstone slides](Module%206%20Presentation%20/Final-capstone-story.pdf), which include draft statements and template placeholders |

The API and web scraping exercises use separate inputs. The technology rankings come from the developer survey.

**Abdulmajeed Abdulraheem**
