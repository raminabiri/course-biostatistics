source("r/M79_L1.R")
print(d)
print(data.frame(ratio=2^d$log2fc,rank=rank(d$p),scaled=d$p*nrow(d)/rank(d$p),q))
print(p)
