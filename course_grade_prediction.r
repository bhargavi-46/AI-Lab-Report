# Install and load necessary packages
if (!require("bnlearn")) install.packages("bnlearn")
library(bnlearn)

# Load the dataset
# Make sure '2020_bn_nb_data.txt' is in your working directory
data <- read.table("2020_bn_nb_data.txt", header = TRUE, colClasses = "factor")

# --- Part 1: Learn Dependencies and CPTs ---
cat("--- Learning Bayesian Network Structure ---\n")
# Learn the structure of the Bayesian network from data
# Using Hill-Climbing algorithm
bn_structure <- hc(data[, -ncol(data)]) # Exclude the internship column for now
print("Learned Network Structure (Edges):")
print(arcs(bn_structure))
plot(bn_structure)

# Learn the parameters (CPTs)
bn_fitted <- bn.fit(bn_structure, data[, -ncol(data)])
cat("\nCPT for PH100:\n")
print(bn_fitted$PH100)

# --- Part 2: Predict PH100 Grade ---
cat("\n--- Predicting PH100 Grade ---\n")
# Query: P(PH100 | EC100=DD, IT101=CC, MA101=CD)
prediction <- cpquery(bn_fitted,
                      event = (PH100 == "AA" | PH100 == "AB" | PH100 == "BB" | PH100 == "BC" | PH100 == "CC" | PH100 == "CD" | PH100 == "DD" | PH100 == "F"),
                      evidence = (EC100 == "DD" & IT101 == "CC" & MA101 == "CD"),
                      method = "lw") # Likelihood Weighting for inference

# The query above gives the probability, but we need the most likely grade.
# A more direct way is to check probabilities for each grade.
grades <- levels(data$PH100)
probabilities <- sapply(grades, function(g) {
  cpquery(bn_fitted, event = (PH100 == g),
          evidence = (EC100 == "DD" & IT101 == "CC" & MA101 == "CD"))
})
predicted_grade <- names(which.max(probabilities))
cat("Predicted grade for PH100 is:", predicted_grade, "\n")
print("Probabilities for each grade in PH100:")
print(probabilities)


# --- Part 3 & 4: Naive Bayes vs. Dependent Model for Internship Prediction ---
cat("\n--- Internship Qualification Prediction ---\n")
set.seed(123) # for reproducibility
n_repeats <- 20
nb_accuracies <- numeric(n_repeats)
bn_accuracies <- numeric(n_repeats)

for (i in 1:n_repeats) {
  # Split data
  train_indices <- sample(1:nrow(data), 0.7 * nrow(data))
  train_data <- data[train_indices, ]
  test_data <- data[-train_indices, ]

  # Naive Bayes Classifier (features are independent)
  nb_model <- naive.bayes(train_data, "Internship")
  nb_pred <- predict(nb_model, test_data)
  nb_accuracies[i] <- sum(nb_pred == test_data$Internship) / nrow(test_data)

  # Bayesian Network Classifier (features may be dependent)
  # Using Tree-Augmented Naive Bayes (TAN)
  tan_structure <- tree.bayes(train_data, "Internship")
  bn_model <- bn.fit(tan_structure, train_data)
  bn_pred <- predict(bn_model, "Internship", test_data)
  bn_accuracies[i] <- sum(bn_pred == test_data$Internship) / nrow(test_data)
}

cat("\nAverage Accuracy for Naive Bayes (Independent Features):", mean(nb_accuracies), "\n")
cat("Average Accuracy for Bayesian Network (Dependent Features):", mean(bn_accuracies), "\n")
