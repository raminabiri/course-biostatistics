distance <- abs(outer(0:2,0:2,"-"))
models <- list(independent=diag(3),exchangeable=ifelse(distance==0,1,.4),AR1=.4^distance)
print(models)
stopifnot(abs(models$AR1[1,3]-.16)<1e-12)
if (requireNamespace("geepack",quietly=TRUE)) {
  d <- read.csv("data/M56_binary.csv")
  d <- d[order(d$id,d$time),]
  d$cluster <- match(d$id, unique(d$id))
  d$wave <- d$time + 1L
  stopifnot(all(table(d$cluster) == 3), !anyDuplicated(d[c("cluster","wave")]))
  for (s in c("independence","exchangeable","ar1")) {
    fit <- geepack::geeglm(completed~group,data=d,id=cluster,waves=wave,
                            family=binomial(),corstr=s)
    result <- summary(fit)$coefficients
    stopifnot(all(is.finite(as.matrix(result))), all(result[,2] > 0), fit$geese$error == 0)
    print(s)
    print(result)
  }
} else message("Optional geepack fits skipped; matrix calculations completed.")
