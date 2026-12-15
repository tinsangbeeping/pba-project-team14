# From the root of the RStudio project use source("final_project/report/inspect.R").
here <- getwd()
if (dir.exists("final_project/report")) setwd("final_project/report")
tryCatch({
  source("visuals.R",encoding="UTF-8")
  source("checks.R",encoding="UTF-8")
  print(main)
  print(coef_table)
  print(checks)
  print(models)
  if(interactive()) View(results)
},finally=setwd(here))
