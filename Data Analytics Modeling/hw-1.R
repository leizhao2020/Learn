# library(kernlab)
# # getwd()
# # list.files()
# data <- read.table("credit_card_data.txt", header = F)
# # data_Header <- read.table("credit_card_data-headers.txt")
# 
# # str(data_Header)
# # head(data_Header)
# # plot(data=data_Header,x=data$V11)
# # call ksvm.  Vanilladot is a simple linear kernel.
# model <- ksvm(as.matrix(data[,1:10]),as.factor(data[,11]), 
#               type="C-svc", kernel = "stringdot", C=100, scaled=TRUE)
# model
# 
# # calculate a1.am
# a <- colSums(model@xmatrix[[1]] * model@coef[[1]])
# a
# # calculate a0
# a0 <- model@b
# a0
# # see what the model predicts
# pred <- predict(model,data[,1:10])
# pred
# # see what fraction of the model's predictions match the actual classification
# sum(pred == data[,11]) / nrow(data)

library(kknn)
my_Data <- read.table("credit_card_data.txt", header = F)
pred <- rep(0,(nrow(my_Data)))
value <- c(1:20)

for (k in 1:20) {
  for (i in 1:nrow(my_Data)){
    model<- kknn(V11~.,
               my_Data[-i,],my_Data[i,],k=k, scale = T)
    pred[i] <- as.integer(fitted(model)+0.5)
    }

  acc <- sum(pred == my_Data[,11]) / nrow(my_Data)
  # print(acc)
  value[k] <- acc}
print(value)
# plot(c(1:20),value)
max(value)

library(lattice)
library(ggplot2)
library(e1071)
library(caret)
set.seed(100)
trControl <- trainControl(method  = "cv", number  = 10)
fit <- train(as.factor(V11)~V1+V2+V3+V4+V5+V6+V7+V8+V9+V10, data=my_Data,
             method     = "knn",
             # tuneGrid   = expand.grid(k = 1:10),
             trControl  = trControl,
             metric     = "Accuracy",
             preProcess = c("center", "scale"),
             tuneLength = 20
             )
fit


set.seed(4523)
knn_fit <- train(as.factor(V11)~V1+V2+V3+V4+V5+V6+V7+V8+V9+V10,
                 my_Data,
                 method = "knn", # choose knn model
                 trControl=trainControl(
                   method="repeatedcv", # k-fold cross validation
                   number=10, # number of folds (k in cross validation)
                   repeats=5), # number of times to repeat k-fold cross validation
                 preProcess = c("center", "scale"), # standardize the data
                 tuneLength = 20,
                 metric     = "Accuracy"
                 ) # max number of neighbors (k in nearest neighbor)
knn_fit

ratio <- c(train=0.6,test=0.2,val=0.2)
split_ratio <- sample(cut(seq(nrow(my_Data)), 
                          nrow(my_Data)*cumsum(c(0,ratio)),
                          labels = names(ratio)
                          ))
data_split <- split(my_Data,split_ratio)
str(data_split$train)
head(data_split$val)

library(kknn)
set.seed(12345)

value <- c(1:30)

for (k in 1:30) {
                 model<- kknn(V11~.,
                 data_split$train,data_split$val,k=k, scale = T)
                 pred <- as.integer(fitted(model)+0.5)
                 acc <- sum(pred == data_split$val[,11]) / nrow(data_split$val)
                 print(acc)
                 value[k] <- acc}


print(value)
# plot(c(1:20),value)
max(value)


model <- kknn(V11~.,data_split$train,data_split$test,k=10, scale = T)
pred <- as.integer(fitted(model)+0.5)
acc <- sum(pred == data_split$test[,11]) / nrow(data_split$test)
acc








