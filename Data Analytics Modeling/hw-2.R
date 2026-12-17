library(ggplot2)
getwd()
list.files()
my_data <- read.table("iris.txt", header = T)
print(any(is.na(my_data)))
summary(my_data)
head(my_data)

species <- my_data$Species
num_data <- my_data[-5]
head(num_data)
scaled_data <- scale(num_data)
head(scaled_data)

distance <- c(1:20)
for (k in 1:20) {
  distance[k] <- kmeans(scaled_data, k)$tot.withinss
  }

print(distance)  
plot(c(1:20), distance, 
     xlab = "Number of clusters", 
     ylab = "Total distance", 
     type = "b")


model_2 <- kmeans(scaled_data, 2)
model_2
table(species,model_2$cluster)

model_3 <- kmeans(scaled_data, 3)
model_3
table(species,model_3$cluster)
(150-16)/150
model_4 <- kmeans(scaled_data, 4)
model_4
table(species,model_4$cluster)

scaled_data <- data.frame(scaled_data)
ggplot(scaled_data, aes(Petal.Length, Petal.Width, 
      color=model_3$cluster)) + geom_point()
ggplot(scaled_data, aes(Petal.Length, Petal.Width, 
      color=species)) + geom_point()

ggplot(scaled_data, aes(Sepal.Length, Sepal.Width, 
      color=model_3$cluster)) + geom_point()
ggplot(scaled_data, aes(Sepal.Length, Sepal.Width, 
      color=species)) + geom_point()

ggplot(scaled_data, aes(Sepal.Length, Petal.Length, 
      color=model_3$cluster)) + geom_point()
ggplot(scaled_data, aes(Sepal.Length, Petal.Length, 
      color=species)) + geom_point()

ggplot(scaled_data, aes(Sepal.Width, Petal.Width, 
      color=model_3$cluster)) + geom_point()
ggplot(scaled_data, aes(Sepal.Width, Petal.Width, 
      color=species)) + geom_point()

ggplot(scaled_data, aes(Sepal.Width, Petal.Length, 
      color=model_3$cluster)) + geom_point()
ggplot(scaled_data, aes(Sepal.Width, Petal.Length, 
      color=species)) + geom_point()

list.files()
my_data <- read.table("uscrime.txt", header = T)
head(my_data)
summary(my_data)
test_data <- my_data$Crime
boxplot(test_data, ylim = c(200,2000))
?boxplot
library(ggplot2)
qplot(x=test_data, data = test_data)+scale_x_discrete(breaks=1:46)

hist(my_data$Crime, breaks = sqrt(nrow(test_data)))

nrow(test_data)
library(outliers)
grubbs.test(test_data)
grubbs.test(test_data,type=10,opposite = T)

