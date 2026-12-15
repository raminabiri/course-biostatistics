values <- read.csv("data/measurements.csv")
a <- values$value[values$group == "A"]
b <- values$value[values$group == "B"]
events <- read.csv("data/events.csv")$event
mean_ci <- t.test(a)$conf.int
exact_ci <- binom.test(sum(events),length(events))$conf.int
wilson <- prop.test(sum(events),length(events),correct=FALSE)$conf.int
diff_ci <- t.test(a,b)$conf.int
stopifnot(abs(wilson[1]-.02786648)<1e-6)
cat("Wilson:", wilson, "\n")
stopifnot(abs(mean_ci[1]-45.87)<.01, abs(exact_ci[2]-.317)<.001, abs(diff_ci[2]-9.41)<.02)
cat("L1:", mean_ci, "\nL2:", exact_ci, "\nL3:", diff_ci, "\n")
