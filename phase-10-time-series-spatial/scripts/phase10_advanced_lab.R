# Run from phase-10-time-series-spatial: Rscript scripts/phase10_advanced_lab.R
# Base R reference implementation; optional INLA with --inla. Not run in rewrite environment.
d <- read.csv("M71-disease-mapping-spatial-clusters/data/M71_grid16_synthetic.csv")
d <- d[order(d$area_id),]
e <- read.csv("M71-disease-mapping-spatial-clusters/data/M71_M72_rook_undirected_edges.csv")
n <- nrow(d); B <- matrix(0,n,n)
for(k in seq_len(nrow(e))) {
  i <- match(e$from_area[k],d$area_id); j <- match(e$to_area[k],d$area_id)
  B[i,j] <- B[j,i] <- 1
}
D <- diag(rowSums(B)); W <- solve(D,B); I <- diag(n)
stopifnot(isSymmetric(B),sum(B)==48,max(abs(rowSums(W)-1))<1e-12)
y <- log((d$observed+.5)/(d$expected+.5))
X <- cbind(1,d$grid_row,d$grid_col)
moran <- function(v) { z <- v-mean(v); as.numeric(n/sum(B)*crossprod(z,B%*%z)/sum(z^2)) }
profile <- function(r, kind, full=FALSE) {
  A <- I-r*W
  xx <- if(kind=="SAR") X else A%*%X
  ay <- A%*%y
  beta <- qr.solve(xx,ay)
  eps <- drop(ay-xx%*%beta)
  v <- mean(eps^2)
  nll <- n/2*(log(2*pi*v)+1)-as.numeric(determinant(A,logarithm=TRUE)$modulus)
  if(full) list(nll=nll,beta=beta,eps=eps,A=A) else nll
}
ols <- qr.solve(X,y)
print(c(OLS_Moran=moran(y-X%*%ols)))
for(kind in c("SAR","SEM")) {
  op <- optimize(profile,c(-.98,.98),kind=kind)
  f <- profile(op$minimum,kind,TRUE)
  print(c(model=kind,parameter=op$minimum,AIC=2*f$nll+2*(ncol(X)+2),Moran=moran(f$eps)))
  if(kind=="SAR"){
    impact <- solve(f$A)*as.numeric(f$beta[2])
    direct <- mean(diag(impact)); total <- sum(impact)/n
    print(c(direct=direct,indirect=total-direct,total=total))
    stopifnot(abs(total-f$beta[2]/(1-op$minimum))<1e-8)
  }
}
Q <- D-.7*B
stopifnot(min(eigen(Q,symmetric=TRUE,only.values=TRUE)$values)>0)
u <- solve(10*I+2*Q,10*(y-X%*%ols))
print(range(u))
ee <- eigen(D-B,symmetric=TRUE)
keep <- ee$values>1e-8
stopifnot(sum(keep)==n-1)
C <- ee$vectors[,keep,drop=FALSE]%*%diag(1/ee$values[keep])%*%t(ee$vectors[,keep,drop=FALSE])
scale <- exp(mean(log(diag(C)))); Cstar <- C/scale
stopifnot(abs(exp(mean(log(diag(Cstar))))-1)<1e-8)
V <- .4^2*(.4*I+.6*Cstar)
print(c(ICAR_scale=scale,BYM2_min_eigen=min(eigen(V,symmetric=TRUE,only.values=TRUE)$values)))
dist <- as.matrix(dist(d[,c("grid_row","grid_col")]))
local <- function(i,h,exclude=FALSE) {
  w <- exp(-dist[i,]^2/(2*h*h)); if(exclude) w[i] <- 0
  qr.solve(X*sqrt(w),y*sqrt(w))
}
hs <- c(.6,1,1.5,2,4)
cv <- sapply(hs,function(h) mean(sapply(seq_len(n),function(i) (y[i]-sum(X[i,]*local(i,h,TRUE)))^2)))
h <- hs[which.min(cv)]
print(c(h=h,RMSE=sqrt(min(cv)),range(sapply(seq_len(n),function(i) local(i,h)[2]))))
# Prospective single-area tail probabilities. Use only observed columns.
p <- read.csv("M72-spatial-regression-spatiotemporal/data/M72_area_month_panel_synthetic.csv")[,c("area_id","month","expected","cases")]
tr <- aggregate(cbind(cases,expected)~area_id,p[p$month<=12,],sum)
tr$rr <- (tr$cases+5)/(tr$expected+5)
test <- p[p$month>12,]
test$mu <- test$expected*tr$rr[match(test$area_id,tr$area_id)]
test$tail <- ppois(test$cases-1,test$mu,lower.tail=FALSE)
test$flag <- test$tail<=.05/n
stopifnot(nrow(test)==384)
# Truth read only after flags frozen.
truth <- read.csv("M72-spatial-regression-spatiotemporal/data/M72_area_month_panel_synthetic.csv")[,c("area_id","month","truth_outbreak")]
ev <- merge(test,truth,by=c("area_id","month"))
print(table(alert=ev$flag,truth=ev$truth_outbreak))
stopifnot(sum(ev$flag & ev$truth_outbreak==1)==8,sum(ev$flag & ev$truth_outbreak==0)==2)
# Optional full Poisson BYM2 model, unexecuted; requires INLA (official install instructions).
# Fits cross-sectional M71 counts, not prospective labels.
if("--inla" %in% commandArgs(trailingOnly=TRUE)) {
  if(!requireNamespace("INLA",quietly=TRUE)) stop("Install INLA from https://www.r-inla.org/download-install")
  gpath <- tempfile()
  lines <- c(as.character(n),sapply(seq_len(n),function(i) paste(c(i,sum(B[i,]),which(B[i,]==1)),collapse=" ")))
  writeLines(lines,gpath)
  g <- INLA::inla.read.graph(gpath)
  d$idx <- seq_len(n)
  f <- observed ~ 1 + grid_row + grid_col + f(idx,model="bym2",graph=g,
        scale.model=TRUE,constr=TRUE,
        hyper=list(prec=list(prior="pc.prec",param=c(1,.01)),
                   phi=list(prior="pc",param=c(.5,.5))))
  fit <- INLA::inla(f,family="poisson",data=d,E=d$expected,
        control.predictor=list(compute=TRUE),
        control.compute=list(waic=TRUE,cpo=TRUE))
  print(fit$summary.fixed)
  print(fit$summary.hyperpar)
  print(fit$waic)
  unlink(gpath)
}
