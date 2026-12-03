#include <stdlib.h>
#include <string.h>

int pool_size_c(const char *s) {
  char *p = NULL;
  if (s && strlen(s) > 3) p = malloc(16);
  return (int)strlen(p);
}
