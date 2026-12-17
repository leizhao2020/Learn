rm(list = ls())
getwd()
list.files()
library(ggplot2)

my.data <- read.table("uscrime.txt", header = T)
my.data

pca <- prcomp(my.data[,-16], center = T, scale. = T)
summary(pca)
pca$rotation
pca$x
biplot(pca, scale = 0)
biplot(pca, choices = 3:4, scale = 0)

VE <- pca$sdev^2
PVE <- VE/sum(VE)
round(PVE,2)

plot(c(1:15),PVE, xlab = "PC number", ylab = "PVE", type = "b")

PVEplot <- qplot(c(1:15), PVE) + 
  geom_line() + 
  xlab("PC number") + 
  ylab("PVE") +
  ggtitle("Scree Plot")
PVEplot

pca5 <- data.frame(cbind(pca$x[,1:5], my.data[,16]))
pca5

pca.lm <- lm(pca5$V6~., pca5)
summary(pca.lm)

####
library(lattice)
library(caret)
library(rpart)
library(rpart.plot)
library(dplyr) 
library(ipred)
library(tree)
set.seed(124354)
ml <- rpart(my.data$Crime~., my.data, method = "anova")
ml
summary(ml)
rpart.plot::rpart.plot(ml)
plotcp(ml)
printcp(ml)

optimal_ml <- rpart(my.data$Crime~., my.data, method = "anova",
                    control = list(minsplit = 4, maxdepth = 8, cp = 0.01))

summary(optimal_ml)
rpart.plot::rpart.plot(optimal_ml)
plotcp(optimal_ml)
printcp(optimal_ml)
# datatree<- tree(my.data$Crime~., my.data)
# summary(datatree)
# plot(datatree)
# text(datatree)

ml$cptable

test <- data.frame(M = 14.0,
                   So = 0,
                   Ed = 10.0,
                   Po1 = 12.0,
                   Po2 = 15.5,
                   LF = 0.640,
                   M.F = 94.0,
                   Pop = 150,
                   NW = 1.1,
                   U1 = 0.120,
                   U2 = 3.6,
                   Wealth = 3200,
                   Ineq = 20.1,
                   Prob = 0.04,
                   Time = 39.0)

pred <- predict(optimal_ml)
pred

RMSE(pred, my.data$Crime)

SSE = sum((pred - my.data[,16])^2)
SSt = sum((my.data[,16] - mean(my.data[,16]))^2)
R_square <- 1-(SSE/SSt)
R_square

library(randomForest)
ml.forest <- randomForest(my.data$Crime~., my.data)
ml.forest
plot(ml.forest)
ml.forest$mse
which.min(ml.forest$mse)
ml.forest$mtry
ml.forest$importance

pred <- predict(ml.forest)
pred

SSE = sum((pred - my.data[,16])^2)
SSt = sum((my.data[,16] - mean(my.data[,16]))^2)
R_square <- 1-(SSE/SSt)
R_square


ml.forest2 <- randomForest(my.data$Crime~., my.data, ntree = 50, mtry=10)
ml.forest2
plot(ml.forest2)

###

list.files()
my_data <- read.table("germancredit.txt", header = F)
my_data <- data.frame(my_data)
summary(my_data)
str(my_data)

ratio <- c(train=0.7,test=0.3)
split_ratio <- sample(cut(seq(nrow(my_data)), 
                          nrow(my_data)*cumsum(c(0,ratio)),
                          labels = names(ratio)
))
data_split <- split(my_data,split_ratio)
train <- data_split$train
test <- data_split$test
head(train)
head(test)

ml <- glm(as.factor(train$V21)~., family = binomial(link = "logit"), data = train)
ml
summary(ml)
exp(coef(ml))
confint(ml)
library(pscl)
list(ml=pscl::pR2(ml)["McFadden"])

pred <- predict(ml,newdata = test, type = "response")
pred
list(ml=table(test$V21, pred>0.5))
library(ROCR)
# roc_val <-roc(test$V21,round(pred))

xx <- as.matrix(table(test$V21, pred>0.5))
xx

x <- prediction(pred, test$V21)
y <- performance(x, measure = "tpr", x.measure = "fpr")
plot(y)

auc <- performance(x,measure = "auc")
auc@y.values

?performance
