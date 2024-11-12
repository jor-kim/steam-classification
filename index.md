# Introduction

With over 3 billion gamers worldwide and bringing in more revenue than all other forms of entertainment, video games have become one of the most popular forms of entertainment in the world (Arora, 2024). With more games being created now than ever before, it's become difficult to search for a new favorite game.

## Problem

Steam, the largest PC game platform, has a own recommendation system where they display games similar to one a player owns. However, this system regularly displays popular games that avid users will already know about, and often are not very similar. Additionally, Steam has a categorical tagging system to label games, but it is still too restrictive and too difficult to search with. Knowing these issues, our group aims to create a clustering tool to group games into more niche categories.

## Literature Review

Classification analysis on games has been performed a number of times before. Xiaozhou Li (2020) performed exploratory factor analysis specifically on Steam games and tags, and Horppu et al. (2021) created a classification tool to predict the genre of a particular game based on description.

# Method

![image](Confusion_Matrix.png "Confusion Matrix")

## Database

We plan to use a Kaggle database of all Steam games, which includes the game’s title, description, Steam tags, price, release date, user rating, and user reviews. We will also use the website “How Long to Beat”, which is a database for the length of a game.

Links:

* [https://www.kaggle.com/datasets/antonkozyriev/game-recommendations-on-steam/data](https://www.kaggle.com/datasets/antonkozyriev/game-recommendations-on-steam/data)  
* [https://howlongtobeat.com/](https://howlongtobeat.com/)

## Preprocessing

We must clean the dataset, especially the game’s descriptions and most popular reviews, to ensure actionable information in the form of keywords. Without cleaning, the text will be near unusable and bloated. Duplicate data points should be removed, and missing data points should be filled with appropriate values. We then encode the categorical variables, such as the tags and cleaned descriptions, to numerics for the computer to process. Finally, we perform data standardization to center means and create common variances so dimensions don’t have unfair sway on due to how it was encoded.

## Algorithms

The algorithms that we have identified as potentially useful are:

* **GMM** \- With a GMM, we can perform model-based clustering in which we can group games together  
* **SVM** \- The support vector machine can classify where a new data point would be placed, meaning we can give it a hypothetical game and find what games would be closely related to it.  
* **HDBSCAN** \- A clustering algorithm that hierarchically clusters its points. This would be excellent for creating both broad and more specific groups to understand what games may not be close together but still related.  
* **Content-Based Filtering** \- A recommendation algorithm where, given a set of items, it will recommend the most similar item. This is incredibly useful for someone requesting a game similar to 2 or 3 other games.

- **Data Preprocessing Method Implemented:** We implemented multiple proposed pre-processing methods. Firstly, we cleaned the dataset via removing irrelevant data points such as duplicate games, soundtracks, art books, and software. This required combing the dataset algorithmically as well as manually to find keywords that would indicate superfluous data. Furthermore, we removed unimportant dimensions that we did not expect to influence the quality of the recommendations from the prior dataset, such as discounts and augmented prices.  The Kaggle dataset we were using was far from perfect for providing us relevant information as we began to analyze it. Therefore, we also added additional quantitative dimensions, such as playtime, to the dataset by integrating data from the website How Long to Beat. This required additional data-scraping through How Long to Beat’s API. Finally, as a large proportion of our data turned out to not have sufficient data, we deleted these points such as to not overgeneralize our data, and to cull our data set further as to not have too many values. Values assumed to be invalid or inaccurate were also cleaned and edited to be more accurate, such as the playtime of a game showing to take longer to complete the main story than completing all side-quests due to the user driven nature of How Long to Beat.

- **ML Algorithm / Model Implemented / Supervised Learning or Unsupervised Method Implemented:** We chose to implement Naive Bayes as it appeared to be a better model for recommendation systems than the ones we had originally proposed. We thought Naive Bayes would end up being faster, easier to implement, and more suited to the number of parameters we had. Naive Bayes is a supervised learning algorithm, meaning the data has already been sorted into groups. In this case, the games have already been classified by the label given to their average ratings on Steam. This made Naive Bayes an ideal model to implement at least for our project midpoint, as it would allow us to assess how viable the project was in the short term and what we would need to change without investing too much too early on.

# Goal

These analyses will yield the following metrics:

* **Cohen’s Kappa** would measure the alignment between predicted clusters and actual game categories, allowing us to see how effective our clustering algorithm is compared to the already existing classification system used by Steam.  
* The **V-measure score** will tell us how good our clustering process is, and complete clusters will allow for niche expansions on Steam's current categories.  
* The **Top-K Accuracy Score** would measure how frequently predicted labels would appear in true labels, telling us if our clustering tool is able to accurately analyze genres and their relevance to the user.

We expect to find clusters of games that will allow us to group existing games and theoretical games that are searched. We’ll also identify what classifications are made to games that may not have proper classification prior.

- **Visualizations: Inside assets / Confusion Matrix
- **Quantitative Metrics:** As stated below, our quantitative metrics include accuracy, for which our model did not do well. While our accuracy for our training data was very high, at 99.84%, our accuracy for our testing data turned out much lower, at a low 15.77%. This indicates to us that our model was overfitting our training data. To address this, we could decrease the number of dimensions by removing less relevant features.  
- **Analysis of Algorithm / Model:** Ultimately, our implementation of Naive Bayes did not result in a model that was accurately able to predict the average rating of a game based on its price point. Our model accuracy score was a measly 15.77%, meaning that it only correctly predicted the rating of a game less than 16% percent of the time. We will likely need to pursue other models to achieve better accuracy in predicting recommendations for games based on different parameters. Our visualization shows this, showing that it frequently does not label the reviews correctly based on the original model.  
- **Next Steps:** We plan to refine the Naive Bayes model, ensuring that our model is accurately inputting and transformation data such that we increase our accuracy. We also plan to implement our other quantitative metrics such that we can ensure that our models are actually performing as expected. Additional preprocessing should also be performed to see if normalization of data may help, as well as additional dimensions such as Steam tags and genre being useful for categorization. Finally, we will implement two other models to try to figure out what works best for the recommendation system. Text analysis and cleaning will also be necessary for other models.

# References

\[1\] X. Li, “Towards factor-oriented understanding of video game genres using exploratory factor analysis on Steam Game Tags,” 2020 IEEE International Conference on Progress in Informatics and Computing (PIC), vol. 3, pp. 207–213, Dec. 2020\. doi:10.1109/pic50277.2020.9350753

\[2\] I. Horppu et al., Automatic Classification of Games using Support Vector Machine, 2021\. doi:10.48550/arXiv.2105.05674

\[3\] K. Arora, “Council post: The Gaming Industry: A behemoth with unprecedented global reach,” Forbes, [https://www.forbes.com/councils/forbesagencycouncil/2023/11/17/the-gaming-industry-a-behemoth-with-unprecedented-global-reach/](https://www.forbes.com/councils/forbesagencycouncil/2023/11/17/the-gaming-industry-a-behemoth-with-unprecedented-global-reach/) (accessed Oct. 4, 2024).

# Extra

## Gantt Chart

[https://docs.google.com/spreadsheets/d/1COhf-dEsvwDQb1MIrLNSjtyQFBnLniWaHcc7xhpuErE/edit?gid=1567635451\#gid=1567635451](https://docs.google.com/spreadsheets/d/1COhf-dEsvwDQb1MIrLNSjtyQFBnLniWaHcc7xhpuErE/edit?gid=1567635451#gid=1567635451)

## Contribution Table

| Name | Proposal Contributions |
| ----- | ----- |
| Joseph Seo | Methods write up  |
| Jade Spooner | Preprocessing |
| Nick Unger | Model / Algorithm Implementation |
| Jordan Kim | Results and Discussion |