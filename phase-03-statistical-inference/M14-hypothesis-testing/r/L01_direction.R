a <- read.csv("data/measurements.csv")$value
b <- read.csv("data/L01_direction.csv")
for (i in 1:3) {
 x <- na.omit(list(a,b$ct,b$logcfu)[[i]])
 m0 <- c(50,20,8)[i]
 for (alt in c("greater","less","two.sided")) {
  result <- t.test(x,mu=m0,alternative=alt)
  print(result)
 }
}
