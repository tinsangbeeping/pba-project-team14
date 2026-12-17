# Optional companion to setup.R. Run from the RStudio project root.
local({
  stopifnot(file.exists("final_project/requirements.txt"))
  win <- .Platform$OS.type=="windows"
  venv <- ".venv-pba"
  python <- file.path(venv,if(win) "Scripts/python.exe" else "bin/python")
  probe <- "import sys, struct; print(int((3,11) <= sys.version_info[:2] <= (3,13) and struct.calcsize('P')==8))"
  valid <- function(cmd, flags=character()) {
    if(!nzchar(cmd) || !file.exists(cmd)) return(FALSE)
    res <- tryCatch(suppressWarnings(system2(cmd,c(flags,"-c",shQuote(probe)),stdout=TRUE,stderr=TRUE)),
                    error=function(e) character())
    is.null(attr(res,"status")) && identical(tail(res,1),"1")
  }
  run <- function(cmd,args) {
    if(system2(cmd,args)!=0L) stop("Python command failed. Check the preceding output.")
  }
  if(!file.exists(python)) {
    if(dir.exists(venv)) stop("Incomplete .venv-pba folder. Check its contents before moving it aside.")
    versions <- c("3.12","3.13","3.11")
    candidates <- list(c(Sys.getenv("PBA_PYTHON")))
    if(win) {
      for(v in versions) candidates <- c(candidates,list(c(unname(Sys.which("py")),paste0("-",v))))
      for(v in gsub("[.]","",versions)) {
        dir <- paste0("Python",v)
        candidates <- c(candidates,list(file.path(Sys.getenv("LOCALAPPDATA"),"Programs","Python",dir,"python.exe"),
                                       file.path(Sys.getenv("ProgramFiles"),dir,"python.exe")))
      }
    }
    for(nm in c(paste0("python",versions),"python3","python")){
      path <- unname(Sys.which(nm))
      if(!grepl("WindowsApps",path,ignore.case=TRUE)) candidates <- c(candidates,list(path))
    }
    for(candidate in candidates) {
      if(valid(candidate[1],candidate[-1])) {
        run(candidate[1],c(candidate[-1],"-m","venv",venv))
        break
      }
    }
  }
  if(!valid(python)) stop("Need a working 64-bit Python 3.11-3.13. See final_project/report/README.md for the Windows fallback.")
  run(python,"--version")
  run(python,c("-m","pip","install","--disable-pip-version-check","--only-binary=:all:","-r","final_project/requirements.txt"))
  run(python,c("-m","pip","check"))
  run(python,c("-X","utf8","final_project/check_python.py"))
})
