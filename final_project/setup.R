# Run from the repository root in a fresh RStudio session.
# source("final_project/setup.R", encoding = "UTF-8")
local({
  root <- getwd()
  stopifnot(file.exists("pba-project-team14.Rproj"))
  message("R: ", R.version.string, " | Project: ", root)
  git <- Sys.which("git")
  if (nzchar(git)) {
    rev <- function(ref) {
      x <- suppressWarnings(system2(git, c("rev-parse","--verify",ref), stdout=TRUE, stderr=FALSE))
      if (length(x)==1L && is.null(attr(x,"status"))) x else NA_character_
    }
    head_id <- rev("HEAD")
    remote_id <- rev("refs/remotes/origin/team14-merged-report")
    if (is.na(head_id) || is.na(remote_id) || head_id != remote_id) {
      message("GIT: HEAD and cached origin/team14-merged-report do not match or are unavailable. Check git status -sb.")
    } else message("GIT: HEAD matches cached origin/team14-merged-report at ", substr(head_id,1,10))
  } else message("GIT: unavailable in R. Check the Git tab or RStudio Terminal.")
  needed <- c("output/garbage_sales.csv.gz","output/door_folds.txt","output/unified_models.csv",
              "output/unified_folds.csv","output/equivalents.csv","output/unified_residuals.csv",
              "report/figures/door_draws.csv","report/pba.R","report/check_se.R",
              "report/housing/Team14_Merged.pdf","report/showcase.pdf","report/housing/Team14_Merged.qmd","report/showcase.qmd",
              "report/housing/Team14_Poster_A1.pdf","report/housing/Team14_A4_8_Trim.pdf",
              "report/housing/Team14_A4_8_Borderless.pdf","report/housing/compare.py","report/housing/compare.R")
  missing <- needed[!file.exists(file.path("final_project",needed))]
  if(length(missing)) stop("Missing project files: ",paste(missing,collapse=", "))
  message("FILES: data, code, report and poster found.")
  # Test the core analysis independently of package downloads.
  message("Checking five models and 125 training fits. Please wait.")
  # Use the usual attached base packages, excluding restored Global Environment objects.
  work <- new.env(parent=parent.env(globalenv()))
  invisible(capture.output({
    source("final_project/report/pba.R", local=work, encoding="UTF-8")
    source("final_project/report/check_se.R", local=work, encoding="UTF-8")
  }))
  stopifnot(nrow(work$d)==55975L, work$G==27455L, length(work$fits)==5,
            abs(work$headline$metres[2]-345.21468)<.001,
            max(abs(quantile(work$draws$metres,c(.025,.975))-c(256.87054,433.85271)))<.001)
  message("ANALYSIS PASS: 55,975 sales, 27,455 addresses, M1-M5, clustered SEs, 345.21 m and saved bootstrap interval.")
  rm(work)
  # Only the rendering path needs add-on packages.
  packages <- c("knitr","rmarkdown")
  absent <- setdiff(packages,rownames(installed.packages()))
  if(length(absent)) {
    message("Installing missing rendering packages: ",paste(absent,collapse=", "))
    tryCatch({
      lib <- .libPaths()[1]
      if(file.access(lib,2)!=0) {
        lib <- strsplit(Sys.getenv("R_LIBS_USER"),.Platform$path.sep,fixed=TRUE)[[1]][1]
        if(is.na(lib) || !nzchar(lib)) stop("No writable R user library.")
        lib <- path.expand(lib)
        dir.create(lib,recursive=TRUE,showWarnings=FALSE)
        .libPaths(c(lib,.libPaths()))
      }
      install.packages(absent,lib=lib,repos="https://cloud.r-project.org",dependencies=NA,
                       type=if(.Platform$OS.type=="windows") "binary" else getOption("pkgType"))
    },error=function(e) message("Package installation: ",conditionMessage(e)))
  }
  ready <- vapply(packages,requireNamespace,logical(1),quietly=TRUE)
  for (pkg in packages) message(pkg,": ",if(ready[pkg]) as.character(packageVersion(pkg)) else "unavailable")
  exe <- if(.Platform$OS.type=="windows") "quarto.exe" else "quarto"
  bundled <- Sys.getenv("RSTUDIO_QUARTO")
  candidates <- c(Sys.which("quarto"),file.path(bundled,"bin",exe),file.path(bundled,exe),bundled)
  q <- candidates[nzchar(candidates) & file.exists(candidates) & !dir.exists(candidates)][1]
  if(!all(ready) || is.na(q)) {
    message("RENDER PENDING: check knitr, rmarkdown and Quarto. The R walkthrough and saved PDFs are ready.")
  } else {
    test_render <- function() {
      tmp <- tempfile("team14-")
      dir.create(tmp)
      on.exit({setwd(root); unlink(tmp,recursive=TRUE)},add=TRUE)
      stopifnot(file.copy("final_project/report",tmp,recursive=TRUE))
      dir.create(file.path(tmp,"output"))
      src <- file.path("final_project",grep("^output/",needed,value=TRUE))
      stopifnot(all(file.copy(src,file.path(tmp,"output"))))
      setwd(file.path(tmp,"report"))
      name <- "showcase"
      {
        html <- paste0(name,".html")
        if(file.exists(html)) unlink(html)
        message("Rendering ",name,".qmd in a temporary copy...")
        status <- system2(q,c("render",paste0(name,".qmd"),"--to","html","--quiet"))
        if(status!=0 || !file.exists(html) || file.size(html)<1000) stop("Check ",name,".qmd and Quarto output.")
      }
      message("RENDER PASS: showcase.qmd.")
    }
    tryCatch(test_render(),error=function(e) message("RENDER PENDING: ",conditionMessage(e)))
  }
})
