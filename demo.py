from mnp_plasmon import sphere_response

result = sphere_response(wavelength_nm=550.0, radius_nm=25.0, material="Au")
print(result.c_ext, result.c_sca, result.c_abs)
