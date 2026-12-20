source("r/M28_workshop.R")
for (g in list(block,latin)){
  if(identical(g,latin)) print(xtabs(w~u+v,g))
  print(xtabs(value~u+w,g))
  print(table(g$u,g$w))
  pred <- with(g,ave(value,u)+ave(value,w)-mean(value))
  if(identical(g,latin)){
    print(table(g$v,g$w))
    pred <- pred+with(g,ave(value,v)-mean(value))
  }
  print(c(grand=mean(g$value),row=mean(g$value[g$u==0]),method=mean(g$value[g$w==0]),
          first=g$value[1],prediction=pred[1],residual=g$value[1]-pred[1],sse=sum((g$value-pred)^2)))
  ref <- if(identical(g,latin)) lm(value~factor(u)+factor(v)+factor(w),g) else lm(value~factor(u)+factor(w),g)
  stopifnot(max(abs(pred-fitted(ref)))<1e-8)
}
print(a[,1:3])
print(with(nested,table(u,v)))
labs <- aggregate(value~u+v,nested,mean)
print(labs)
print(aggregate(value~u,labs,mean))
test <- t.test(value~u,labs,var.equal=TRUE)
print(c(t=test$statistic,df=test$parameter,p=test$p.value))
stopifnot(abs(test$statistic^2-ff)<1e-8)
z <- reshape(cross,idvar=c("u","v"),timevar="period",direction="wide")
stopifnot(nrow(z)*2==nrow(cross),all(z$w.0+z$w.1==1))
z$change <- z$value.1-z$value.0
print(z)
m <- tapply(z$change,z$v,mean)
print(m)
print(c(method=(m[1]-m[2])/2,period=mean(m),df=df.residual(fit)))
stopifnot(abs((m[1]-m[2])/2-coef(fit)["w"])<1e-9,abs(mean(m)-coef(fit)["period"])<1e-9)
print(c(column=mean(latin$value[latin$v==0]),labs=nrow(labs),rows=nrow(nested),subjects=nrow(z),level=.95))
