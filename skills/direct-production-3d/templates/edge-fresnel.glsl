float edgeFresnel(vec3 normalDirection, vec3 viewDirection, float power) {
  float facing = clamp(dot(normalize(normalDirection), normalize(viewDirection)), 0.0, 1.0);
  return pow(1.0 - facing, max(power, 0.0001));
}
