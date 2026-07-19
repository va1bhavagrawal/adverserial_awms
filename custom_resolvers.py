from omegaconf import OmegaConf

# Define the resolver functions
def replace_slash(value: str) -> str:
    if value is None:
        return ""
    return str(value).replace('/', '_')

def resolve_run_dir(seed, run_name, default_suffix) -> str:
    if run_name is not None and str(run_name).strip() != "" and str(run_name).lower() != "none":
        return f"{seed}_{run_name}"
    return f"{seed}_{default_suffix}"

# Register the resolvers with OmegaConf
OmegaConf.register_new_resolver("replace_slash", replace_slash, replace=True)
OmegaConf.register_new_resolver("resolve_run_dir", resolve_run_dir, replace=True)