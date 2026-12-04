# IBM Data Analyst Capstone | Developer Technology Preferences

I built a Python, SQL, and IBM Cognos capstone to compare the technologies developers used with those they wanted to use the following year. I cleaned and explored survey data, built three dashboards, and checked the technology rankings by counting distinct respondents. The comparison helps training teams identify topics to investigate.

[Current usage dashboard](Module%205%20Dashboard/Current%20Technology%20Usage_P.pdf) · [Future preferences dashboard](Module%205%20Dashboard/Future%20Technology%20Trend_P.pdf) · [Demographics dashboard](Module%205%20Dashboard/Demographics_P.pdf)

## What I found

![Leading technologies by distinct respondents in the historical survey](Images/verified-technology-leaders.svg)

| Technology | Most reported current use | Most selected for the following year |
| --- | --- | --- |
| Programming language | JavaScript (**8,687**) | JavaScript (**6,630**) |
| Database | MySQL (**5,469**) | PostgreSQL (**4,328**) |
| Platform | Linux (**5,811**) | Linux (**5,865**), closely followed by Docker (**5,804**) |
| Web framework | jQuery (**4,629**) | React.js (**4,714**) |

## How I verified it

Counts are distinct respondents per technology and survey field, verified against the [normalized survey CSV](Module%205%20Dashboard/m5_survey_data_technologies_normalised.csv). Respondents could select multiple technologies. The results describe the project's historical survey sample and its stated preferences.

## What action this supports

Prioritize PostgreSQL and React.js for follow-up research when assessing training demand. Compare the survey patterns with current learner needs and job requirements before setting a curriculum.

## What I built

I cleaned survey data in Python, explored distributions and relationships using Python and SQL, and built three Cognos dashboard views covering current technology usage, future preferences, and respondent demographics.

## Technology rankings by distinct respondent

**MySQL led current database use (5,469 respondents), while PostgreSQL led future database interest (4,328 respondents).**

Dark purple marks the leader in each category. Light purple shows the other four entries. All bars use the same scale, and labels show the exact counts.

### Current technology usage

![Top five technologies currently used in each category](Images/current-technology-ranked.svg)

### Future technology preferences

![Top five technologies respondents wanted to use next in each category](Images/future-technology-ranked.svg)

### Original Cognos exports

[Current technology screenshot](Images/Current_Technology.png) · [Future preferences screenshot](Images/Future_Technology.jpg) · [Respondent demographics screenshot](Images/Demographic.jpg)

Some charts in the original current-use export appear to sum respondent IDs. The rankings above count distinct respondents for each technology and survey field.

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
