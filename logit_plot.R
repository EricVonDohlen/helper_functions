
decile_logit_summary <- function(x, y) {
  
  # Capture variable name and strip dataframe prefix
  x_name <- deparse(substitute(x))
  x_name <- sub(".*\\$", "", x_name)
  
  # Keep only complete cases
  keep <- complete.cases(x, y)
  x <- x[keep]
  y <- y[keep]
  
  x <- as.numeric(x)
  
  # Create deciles of x
  deciles <- cut(
    x,
    breaks = quantile(x, probs = seq(0, 1, 0.1), na.rm = TRUE),
    include.lowest = TRUE,
    labels = paste0("D", 1:10)
  )
  
  # Compute summary statistics by decile
  df <- aggregate(
    data.frame(mean_x = x, mean_y = y),
    by = list(decile = deciles),
    FUN = mean
  )
  
  # Compute logit of mean_y
  df$logy <- log(df$mean_y / (1 - df$mean_y))
  
  library(ggplot2)
  ggplot(df, aes(x = mean_x, y = logy)) +
    geom_line() +
    geom_smooth() +
    labs(title = paste0("Logit Plot of ", x_name))
}
