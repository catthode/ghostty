# Catthode for Ghostty

> **From CRT to OLED.** Bringing warmth back to a world of cold themes. [cattho.de](https://cattho.de/)

A true-black Ghostty theme with white phosphor text, an amber cursor, warm highlights, and Catthode's complete ANSI palette.

## Install from GitHub

```sh
mkdir -p ~/.config/ghostty/themes
curl -fsSL https://raw.githubusercontent.com/catthode/ghostty/main/themes/Catthode \
  -o ~/.config/ghostty/themes/Catthode
```

Add this line to `~/.config/ghostty/config`:

```ini
theme = Catthode
```

If you do not already have a Ghostty configuration, the repository's `config` file contains this setting and can be linked directly.

Ghostty reloads its configuration with `Cmd+Shift+,` on macOS and `Ctrl+Shift+,` on Linux.

## Nix

This repository can be used as a non-flake input and linked into a Home Manager configuration:

```nix
inputs.catthode-ghostty = {
  url = "github:catthode/ghostty";
  flake = false;
};

xdg.configFile."ghostty/themes/Catthode".source =
  "${inputs.catthode-ghostty}/themes/Catthode";

programs.ghostty.settings.theme = "Catthode";
```

## Discovery

Ghostty does not have a separate theme store. It loads custom themes from `~/.config/ghostty/themes` and ships a collection of bundled themes. Catthode is also proposed for that bundled ecosystem through [iTerm2-Color-Schemes #741](https://github.com/mbadolato/iTerm2-Color-Schemes/pull/741).

## Remove

Remove the `theme = Catthode` setting, then delete only `~/.config/ghostty/themes/Catthode`.

## License

MIT
