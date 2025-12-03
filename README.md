# CFB-Predictor

## Abstract

Every week since 1936, the Associated Press surveys members of the media covering college football to rank the different Football Bowl Subdivision teams, generating the AP Top 25. This is the defacto official ranking for college teams and becomes an important piece of information the College Football Playoff committee takes into account when determining which teams will get the chance to play for the National Football Championship.

While the AP poll is the gold standard ranking system, it is simply the aggregation of opinions, and often the topic of debate on the Monday morning sports shows. Does Ohio State's win over Texas justify their spot at #1 when Indiana beat Oregon in Eugene? Early on in the season, did Notre Dame deserve to be ranked when they started 0-2? IF Vanderbilt would have beaten Texas, would their chances of a playoff berth be more certain?

The goal of this app is to allow the user to run different hypothetical match-ups and see what the difference in ranking would be. It is an imperfect tool, as the rankings are still subjective, but it does allow for a little peak behind the curtain.

## Data Description

The data used was scraped from ESPN and provides the weekly schedules for teams as well as their AP rankings. There are two main data sets we have been working with. The first, used for training the model contains the weekly details for each FBS team from 2021-2024. Here there is a record containing, a team, their opponent, game details (such as which team won, was it a home game, did it go to overtime etc) and the AP Rank assigned to the team after a given game was played.  The app runs on this same data, but for the 2025 season. This provides the schedules for each team and the current rank for a specific team. 

## Algorithm Description

The app uses a Bayesian linear regression model to generate predictions. I had run through a series of models (OLS, random forest, mixed effects) but the Bayesian approach best represents how the data was generated as well as the actual estimates of the model.

First, if we think about the difference between the Frequentist and Bayesian statistics, it is clear that the bayesian linear regression fits the challenge the best. The Frequentist approach takes a random sample of data and then fits a regression based on that data and end up with a fixed parameter. The Bayesian approach is the opposite. It assumes that the data is fixed and the parameters are a random variable. The AP poll is the aggregation of many different opinions about where teams should be ranked. One broadcaster may say that beating a high ranked team is worth moving up 4 points, while another talking head may say it's only worth moving up 1 ranking point. There is a mean parameter value, but to ignore the full distribution is to ignore what makes the AP Poll special.

Second, the Bayesian approach allows for a much easier way to conceptualize the final prediction. Bayes allows for the use of credible intervals, so instead of just reporting a single point estimate (or contorting confidence intervals into something they are not), the model provides a range of possible values at different levels of certainty. Through trying different types of models, I leaned that the scraped data simply doesn't capture all the variance within the changes in rank, and the Bayesian linear regression honestly represents the difficulty with the prediction. If the model struggles with precision, the estimates reported should reflect that difficulty.

## Tools Used
Beyond the algorithm chosen, there were several tools used to build the app. The app data is hosted in Google drive and uses `streamlit_gsheets` to prevent the app from having to load the data from github every time it boots up. I created the data sets by scraping ESPN and then cleaned that data with `tidyverse` in R. I also used Markov chains as part of the model fitting process. 

## Ethical Concerns
When I initially started this project, I had scraped the 2020 season data as well. However, upon digging in, found that the pandemic really distorted that data. Not all teams played the same number of games, star players were often out, and it was such a strange time to be in college. I decided that because of this distorted data, if we included it in the models, it could create bias problems in the model.

The other potential data issue comes with the NCAA allowing for players to get paid for their name and likeness (NIL) ahead of the 2021 season. This was initially designed to allow players to be paid when they appeared in video games like EA Sports or receive royalties from their jersey sales. As time has gone on, many schools have an NIL budget so they can pay players directly to come to their school. This means the schools with the biggest budgets can pay for the best players. This may bias some of the data we have collected, where the dynasty schools (Ohio State, Alabama etc), may show less movement in the 2024 season than in the 2021 season. 

Finally, there needs to be some care taken in how the model is interpreted. I chose the bayesian approach specifically because it would provide a distribution for the final estimate of rank change rather than just a point estimate. With the data collected, it is pretty tricky to precicely estimate rank change based on an individual game, and the graphical distributions in the app are designed to convey this. It is important that the potential user does not look simply at the point estimate produced by the model and assume that it is a precices number.