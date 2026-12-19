source("r/M44_workshop.R")
z <- read.csv("data/M44_scale.csv")
a <- as.matrix(z[,2:6])
stopifnot(all(a %in% 1:5), !anyDuplicated(z$id))
i <- which(a[,4]==2)[1]
print(a[i,])
a[,4] <- 6-a[,4]
print(a[i,])
print(sum(a[i,]))
V <- cov(a)
print(c(diagonal=sum(diag(V)), off=sum(V)-sum(diag(V)), total=sum(V),
        alpha=5/4*(sum(V)-sum(diag(V)))/sum(V),
        inclusive=cor(a[,4],total), corrected=cor(a[,4],total-a[,4])))
stopifnot(isTRUE(all.equal(sum(V),var(total))))
u <- 1-l^2
res <- cor(a)-tcrossprod(l)-diag(u)
print(c(signal=sum(l)^2, noise=sum(u), omega=sum(l)^2/sum(tcrossprod(l)+diag(u)),
        largest_residual=max(abs(res))))
print(which(abs(res)==max(abs(res)),arr.ind=TRUE))
for(shift in c(0,5)) print(c(shift=shift,r=cor(total,z$total_retest+shift),
                              mean_change=mean(z$total_retest+shift-total)))
p <- plogis(theta3-d)
w <- exp(-drop(patterns[pattern_scores==3,] %*% d))
print(c(patterns=length(w),conditional_first=w[1]/sum(w),expected=sum(p),
        odds_ratio=exp(d[6]-d[1]),shift_error=max(abs(plogis(theta3+5-(d+5))-p))))
stopifnot(abs(sum(p)-3)<1e-8,abs(omega-sum(l)^2/sum(tcrossprod(l)+diag(u)))<1e-8)
