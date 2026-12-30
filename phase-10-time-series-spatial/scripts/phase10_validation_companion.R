# Base R companion to Python M70 and GWR labs; run from Phase 10 directory.
# Not executed in current environment: no Rscript. No extra packages required.
d <- read.csv("M70-time-series/data/M70_monthly72_synthetic.csv")
d$sin12 <- sin(2*pi*d$month/12)
d$cos12 <- cos(2*pi*d$month/12)
fit <- lm(cases ~ month+post+since+sin12+cos12,d)
X <- model.matrix(fit); n <- nrow(X); u <- residuals(fit)
bread <- solve(crossprod(X)); S <- X*u
M <- crossprod(S)
for(l in 1:4){
  C <- crossprod(S[(l+1):n,,drop=FALSE],S[1:(n-l),,drop=FALSE])
  M <- M+(1-l/5)*(C+t(C))
}
H <- bread%*%M%*%bread
for(h in c(0,6,12)){
  C <- c(0,0,1,h,0,0)
  est <- sum(C*coef(fit)); se <- sqrt(drop(t(C)%*%H%*%C))
  print(c(h=h,estimate=est,HAC4_SE=se))
}
g <- glm(cases ~ month+post+since+sin12+cos12+offset(log(population/10000)),
         family=poisson, data=d)
print(exp(coef(g)["post"]))
# Conditional LS forecasts matching Python definitions, not exact ML arima().
forecast <- function(y){
  z <- diff(y); q <- diff(y,lag=12)
  b <- coef(lm(z[-1]~head(z,-1)))
  a <- coef(lm(q[-1]~head(q,-1)))
  c(tail(y,1),y[length(y)-11],tail(y,1)+b[1]+b[2]*tail(z,1),
    y[length(y)-11]+a[1]+a[2]*tail(q,1))
}
pr <- t(sapply(36:71,function(j)forecast(d$cases[1:j])))
err <- pr-d$cases[37:72]
print(rbind(RMSE=sqrt(colMeans(err^2)), MAE=colMeans(abs(err))))
# Nested quadrant GWR, identical h grid and rank/condition thresholds.
a <- read.csv("M71-disease-mapping-spatial-clusters/data/M71_grid16_synthetic.csv")
a <- a[order(a$area_id),]
xy <- as.matrix(a[,c("grid_row","grid_col")]); X <- cbind(1,xy)
y <- log((a$observed+.5)/(a$expected+.5))
block <- (xy[,1]%/%2)*2+(xy[,2]%/%2)
hs <- c(.6,1,1.5,2,4,8)
pred <- function(tr,te,h){
  ans <- rep(NA_real_,length(te))
  for(k in seq_along(te)){
    j <- te[k]; delta <- sweep(xy[tr,,drop=FALSE],2,xy[j,],"-")
    w <- if(is.infinite(h)) rep(1,length(tr)) else exp(-rowSums(delta^2)/(2*h^2))
    A <- X[tr,,drop=FALSE]*sqrt(w)
    if(qr(A)$rank<3 || kappa(A,exact=TRUE)>1e8) return(NULL)
    b <- qr.solve(A,y[tr]*sqrt(w))
    ans[k] <- sum(X[j,]*b)
  }
  ans
}
select_h <- function(outer){
  loss <- sapply(hs,function(h){
    errs <- numeric(0)
    for(k in unique(block[outer])){
      tr <- outer[block[outer]!=k];te <- outer[block[outer]==k]
      p <- pred(tr,te,h);if(is.null(p))return(Inf)
      errs <- c(errs,(p-y[te])^2)
    }
    mean(errs)
  })
  hs[which.min(loss)]
}
pg <- pl <- rep(NA_real_,length(y))
for(k in 0:3){
  tr <- which(block!=k);te <- which(block==k)
  h <- select_h(tr)
  pg[te] <- pred(tr,te,h);pl[te] <- pred(tr,te,Inf)
  print(c(block=k,h=h))
}
stopifnot(all(is.finite(pg)),all(is.finite(pl)))
print(c(GWR_RMSE=sqrt(mean((pg-y)^2)),global_RMSE=sqrt(mean((pl-y)^2))))
