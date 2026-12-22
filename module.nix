# Home Manager module: links the config files listed in configs.nix into
# place. `dotconfigs.enable` turns them all on; each dotconfigs.<tool> can
# be switched off or pointed at a different file.
{ config, lib, pkgs, ... }:
let
  cfg = config.dotconfigs;
  registry = import ./configs.nix { inherit config pkgs; };

  toolOptions = name: entry: {
    enable = lib.mkOption {
      type = lib.types.bool;
      default = cfg.enable;
      defaultText = lib.literalExpression "config.dotconfigs.enable";
      description = "Whether to install the ${entry.description}.";
    };

    source = lib.mkOption {
      type = lib.types.path;
      default = entry.source;
      defaultText = lib.literalMD "the file bundled in `configs/${name}/`";
      description = "The file to link for the ${entry.description}, used as is.";
    };
  };

  enabled = lib.filterAttrs (name: _: cfg.${name}.enable) registry;
in
{
  options.dotconfigs = {
    enable = lib.mkEnableOption "all bundled config files (each dotconfigs.<tool>.enable defaults to this)";
  } // lib.mapAttrs (name: entry: toolOptions name entry) registry;

  config.home.file = lib.mapAttrs' (
    name: entry: lib.nameValuePair entry.target { source = cfg.${name}.source; }
  ) enabled;
}
