rm(list=ls())
getwd()
list.files()


mydata <- read.csv("breast-cancer-wisconsin.data.txt", header = F)

mydata <- data.frame(mydata)

head(mydata)

print(is.na(mydata))
summary(mydata)
str(mydata)

v7 <- mydata$V7
v7 <- as.integer(v7)
v7


for(i in 1:length(v7)){
  if(v7[i] == "?"){v7[i] <- na }else{ v7[i] <- integer(v7[i]) }
}

v7
mydata$V7 <- v7
str(mydata)
head(mydata)
is.na(v7)

library(mice)

?mice




summary(is.na(mydata))
mydata2 <- mydata
mydata2$V7[is.na(mydata2$V7)] <- mean(mydata2$V7,na.rm = T)
mydata2$V7 <- as.integer(mydata2$V7)
mydata2$V7
mydata2



missing <- which(is.na(mydata$V7))
missing
mydata2 <- mydata[-missing,]

model <- lm(V7~V2+V3+V4+V5+V6+V8+V9+V10, mydata2)
model

v7_lm <- predict(model, mydata[missing,])
v7_lm
lm_reg <- mydata
lm_reg[missing,]$V7 <- as.integer(v7_lm)
lm_reg$V7

data_mean <- mice(mydata, method = "pmm")
data_mean <- complete(data_mean)
as.integer(data_mean$V7)

mydata3 <- na.omit(mydata)
summary(is.na(mydata3))


v12 <- as.integer(complete.cases(v7))
mydata5 <- cbind(mydata,v12)
mydata5



