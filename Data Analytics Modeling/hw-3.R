getwd()
list.files()
library(ggplot2)

my_data <- read.table("temps.txt", header = T)
my_data <- data.frame(my_data)
head(my_data)



# x <- colnames(my_data)
# x <- x[-1]

set.seed(1)
x <- 1996:2015
mean_data <- as.matrix(colMeans(my_data[,-1]))
mean_data
plot(mean_data, type = "l")
plot(x=x, y= mean_data, type = "l")
axis(side=1, at=seq(1995, 2016, by=1))
box()

# y <- data.frame(Year = x, Temp = mean_data)
# y
set.seed(2)
model <- HoltWinters(mean_data, gamma = FALSE, beta = FALSE)
model
plot(model)
model$fitted

predict(m,n.ahead = 5)

?seq
# ###
# rm(list = ls())
# 
# # install smooth, forecast packages
# 
# install.packages("smooth")
# library("smooth")
# install.packages("forecast")
# library("forecast")
# 
# # Read data
# data <- read.table("temps.txt", header = TRUE)
# 
# # Avg daily temp each year
# d_avg  <- colMeans(data[,2:21], na.rm = TRUE)
# 
# # Trasform to time series
# d_avg.ts<-ts(d_avg)
# 
# # Setting the random number generator seed so that our results are reproducible
# # (Your solution doesn't need this, but it's usually good practice to do)
# 
# set.seed(1)
# 
# # Plot the data.ts
# plot.ts(d_avg.ts)
# 
# # Exponential Smoothing
# d_avg.ts_forecasts<-HoltWinters(d_avg.ts, beta = FALSE, gamma = FALSE)
# 
# # plot 
# plot(d_avg.ts_forecasts)
# 
# d_avg.ts_forecasts$fitted
# 
# # Forecast
# d_avg.ts_forecasts2<-forecast(d_avg.ts_forecasts, h=5)
# 
# # Plot forecast
# plot(d_avg.ts_forecasts2)

my_data <- read.table("uscrime.txt", header = T)
head(my_data)

set.seed(4)
regmodel <- lm(my_data$Crime~., data = my_data)
regmodel
summary(regmodel)
hist(regmodel$residuals)
plot(regmodel)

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
test
pred <- predict(regmodel,test)
pred

