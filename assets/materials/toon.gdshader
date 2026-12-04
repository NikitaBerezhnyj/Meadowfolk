shader_type spatial;

uniform sampler2D palette : source_color, filter_nearest;
uniform int bands : hint_range(2, 4) = 3;
uniform float shadow_tone : hint_range(0.0, 1.0) = 0.55;

void fragment() {
	ALBEDO = texture(palette, UV).rgb;
	ROUGHNESS = 1.0;
	SPECULAR = 0.0;
}

void light() {
	float lit = clamp(dot(NORMAL, LIGHT), 0.0, 1.0) * ATTENUATION;
	float step_index = min(floor(lit * float(bands)), float(bands - 1));
	float tone = mix(shadow_tone, 1.0, step_index / float(bands - 1));
	DIFFUSE_LIGHT += tone * LIGHT_COLOR / PI;
}
