source("r/M26_workshop.R")
stopifnot(all(complete.cases(data)),!anyDuplicated(data[c("a","b","replicate")]))
print(head(data,1))
print(with(data,table(a,b)))
cells <- aggregate(cbind(y,z)~a+b,data,mean)
print(cells)
diffs <- as.matrix(cells[c(2,4),3:4]-cells[c(1,3),3:4])
print(rbind(diffs,interaction=diffs[2,]-diffs[1,]))
print(by(data[c("y","z")],list(data$a,data$b),cov))
m <- aggregate(cbind(y0,z0,y,z,dy,dz)~a,data,mean)
print(m)
print(m[2,-1]-m[1,-1])
check <- function(Y,small,big){
  fit <- lm(Y~big-1)
  E <- crossprod(resid(fit))
  H <- crossprod(resid(lm(Y~small-1)))-E
  root <- sum(diag(solve(E,H)))
  df <- df.residual(fit)-1
  F0 <- root*df/2
  print(head(resid(fit),1))
  print(E)
  print(H)
  print(c(lambda=root,Pillai=root/(1+root),Wilks=det(E)/det(E+H),
          df=df,F=F0,p=pf(F0,2,df,lower.tail=FALSE)))
  stopifnot(abs(det(E)/det(E+H)-1/(1+root))<1e-8)
  root/(1+root)
}
Y <- as.matrix(data[c("y","z")])
D <- as.matrix(data[c("dy","dz")])
base <- model.matrix(~1,data)
A <- model.matrix(~a,data)
p <- c(check(Y,base,A),check(Y,model.matrix(~a+b,data),model.matrix(~a*b,data)),check(D,base,A))
ref <- c(summary(manova(Y~a,data))$stats["a","Pillai"],
         summary(manova(Y~a*b,data))$stats["a:b","Pillai"],
         summary(manova(D~a,data))$stats["a","Pillai"])
stopifnot(max(abs(p-ref))<1e-8)
