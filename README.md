# DORA scraper

This will scrape lead time and deployment frequency from a Gitlab repo

You will need to get a personal gitlab access token with read only access and place it in `PRIVATE_GITLAB_TOKEN`

The crawler has some projects set up, e.g `projects = {123: "some-repo"}` feel free to change

The frequency is calculated as number of day since the last release.

The lead time is the time of the first commit that was part of the merge request.

## Setup your python environnment

Use `pipenv` !! https://pipenv.readthedocs.io/en/latest/

## Setup the project

`pipenv install --dev`

## Run the scraper

`python src/dora_beta/driver.py`

## Run the tests with coverage - not, not really any test it's more scripty

`pytest --cov=dora_beta`

## Lint the project

`black src`

## Run continual testing

`ptw`
