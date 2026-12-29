#!/usr/bin/env Rscript
# M46: OLS using the same CSV and independent closed-form verification
args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[1] else "data/M46_crossplatform.csv"
d <- read.csv(path, stringsAsFactors = FALSE)
stopifnot(nrow(d) == 8L, all(complete.cases(d[c("x", "y")])))
x <- d$x; y <- d$y; n <- length(x)
sxx <- sum((x - mean(x))^2)
sxy <- sum((x - mean(x)) * (y - mean(y)))
b1 <- sxy / sxx
b0 <- mean(y) - b1 * mean(x)
m <- lm(y ~ x, data = d)
stopifnot(isTRUE(all.equal(unname(coef(m)), c(b0, b1), tolerance = 1e-12)))
stopifnot(isTRUE(all.equal(b1, 20/21, tolerance = 1e-12)))
print(summary(m))
print(confint(m, "x"))
print(predict(m, data.frame(x = 5), interval = "confidence", level = 0.95))
print(predict(m, data.frame(x = 5), interval = "prediction", level = 0.95))
print(cooks.distance(m))
cat("PASS: OLS direct formulas and lm agree.\n")
