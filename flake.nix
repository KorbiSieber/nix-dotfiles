{
  description = "Opinionated default config files (Streamlit, matplotlib, plotly, ruff, ...) as a Home Manager module";

  outputs = { self }: {
    homeModules.default = ./module.nix;
    homeModules.dotconfigs = ./module.nix;
  };
}
