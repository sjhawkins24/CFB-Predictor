# CFB-Predictor

## Abstract

Every week since 1936, the Associated Press surveys members of the media covering college football to rank the different Football Bowl Subdivision teams, generating the AP Top 25. This is the defacto official ranking for college teams and becomes an important piece of information the College Football Playoff committee takes into account when determining which teams will get the chance to play for the National Football Championship.

While the AP poll is the gold standard ranking system, it is simply the aggregation of opinions, and often the topic of debate on the Monday morning sports shows. Does Ohio State's win over Texas justify their spot at #1 when Indiana beat Oregon in Eugene? Early on in the season, did Notre Dame deserve to be ranked when they started 0-2? IF Vanderbilt would have beaten Texas, would their chances of a playoff berth be more certain?

The goal of this app is to allow the user to run different hypothetical match-ups and see what the difference in ranking would be. It is an imperfect tool, as the rankings are still subjective, but it does allow for a little peak behind the curtain.

## Data Description

## Algorithm Description

The app uses a Bayesian linear regression model to generate predictions. I had run through a series of models (OLS, random forest, mixed effects) but the Bayesian approach best represents how the data was generated as well as the actual estimates of the model.

First, if we think about the difference between the Frequentist and Bayesian statistics, it is clear that the bayesian linear regression fits the challenge the best. The Frequentist approach takes a random sample of data and then fits a regression based on that data and end up with a fixed parameter. The Bayesian approach is the opposite. It assumes that the data is fixed and the parameters are a random variable. The AP poll is the aggregation of many different opinions about where teams should be ranked. One broadcaster may say that beating a high ranked team is worth moving up 4 points, while another talking head may say it's only worth moving up 1 ranking point. There is a mean parameter value, but to ignore the full distribution is to ignore what makes the AP Poll special.

Second, the Bayesian approach allows for a much easier way to conceptualize the final prediction. Bayes allows for the use of credible intervals, so instead of just reporting a single point estimate (or contorting confidence intervals into something they are not), the model provides a range of possible values at different levels of certainty. Through trying different types of models, I leaned that the scraped data simply doesn't capture all the variance within the changes in rank, and the Bayesian linear regression honestly represents the difficulty with the prediction. If the model struggles with precision, the estimates reported should reflect that difficulty.

## Tools Used

## Ethical Concerns
