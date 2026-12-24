{ config, pkgs, lib, ... }:{

programs.nixvim = {
  
  enable = true;
  defaultEditor = true;

  keymaps = [
  {
    mode = "n";                 
    key = "<leader>e";          
    action = "<cmd>NvimTreeToggle<CR>"; 
    options = {
      silent = true;            
      desc = "Toggle NvimTree";  
    };
  }
];

    opts = {
       number = true;         
       relativenumber = false; 
       shiftwidth = 2;   
       termguicolors = false;
       background = "dark";  
       laststatus = 0;
    };

    highlight = {
      Comment = { ctermfg = 2; italic = true; };
      Constant = { ctermfg = 3; };
      String = { ctermfg = 6; };
      Identifier = { ctermfg = 4; };
      Function = { ctermfg = 1; bold = true; italic = true; };
      Statement = { ctermfg = 5; };
      Keyword = { ctermfg = 5; bold = true; italic = true; };
      Type = { ctermfg = 3; };
      Special = { ctermfg = 6; };
      Character = { ctermfg = 3; };
      Boolean = { ctermfg = 3; };
      Number = { ctermfg = 3; };
      Float = { ctermfg = 3; };
      Conditional = { ctermfg = 5; };
      Repeat = { ctermfg = 3; };
      Label = { ctermfg = 3; };
      Operator = { ctermfg = 3; };
      Exception = { ctermfg = 3; };
      PreProc = { ctermfg = 3; };
      Include = { ctermfg = 3; };
      Define = { ctermfg = 3; };
      Macro = { ctermfg = 3; };
      Precondit = { ctermfg = 3; };
      StorageClass = { ctermfg = 3; };
      Structure = { ctermfg = 3; };
      Typedef = { ctermfg = 3; };
      SpecialChar = { ctermfg = 3; };
      SpecialComment = { ctermfg = 3; };
      Tag = { ctermfg = 3; };
      Delimiter = { ctermfg = 3; };
      Debug = { ctermfg = 3; };




      "@variable" = { ctermfg = 6; };
      "@function" = { ctermfg = 1; bold = true; italic = true;};
      "@keyword" = { ctermfg = 4; bold = true; italic = true; };
      "@string" = { ctermfg = 5; };
      "@type" = { ctermfg = 3; };
      "@comment" = { ctermfg = 2; italic = true; };
      "@variable.builtin" = { ctermfg = 1; italic = true; };
      "@variable.parameter" = { ctermfg = 6; italic = true; };
      "@variable.parameter.builtin" = { ctermfg = 1; italic = true; };
      "@variable.member" = { ctermfg = 4; };

      "@constant" = { ctermfg = 3; };
      "@constant.builtin" = { ctermfg = 3; bold = true; };
      "@constant.macro" = { ctermfg = 5; };

      "@module" = { ctermfg = 3; };
      "@module.builtin" = { ctermfg = 3; italic = true; };
      "@label" = { ctermfg = 5; };

      "@string.documentation" = { ctermfg = 2; italic = true; };
      "@string.regexp" = { ctermfg = 6; };
      "@string.escape" = { ctermfg = 6; bold = true; };
      "@string.special" = { ctermfg = 6; };
      "@string.special.symbol" = { ctermfg = 6; };
      "@string.special.path" = { ctermfg = 6; underline = true; };
      "@string.special.url" = { ctermfg = 6; underline = true; };

      "@character" = { ctermfg = 6; };
      "@character.special" = { ctermfg = 6; bold = true; };

      "@boolean" = { ctermfg = 3; bold = true; };
      "@number" = { ctermfg = 3; };
      "@number.float" = { ctermfg = 3; };

      "@type.builtin" = { ctermfg = 3; italic = true; };
      "@type.definition" = { ctermfg = 3; bold = true; };

      "@attribute" = { ctermfg = 5; italic = true; };
      "@attribute.builtin" = { ctermfg = 5; bold = true; italic = true; };
      "@property" = { ctermfg = 4; };

      "@function.builtin" = { ctermfg = 1; italic = true; };
      "@function.call" = { ctermfg = 1; };
      "@function.macro" = { ctermfg = 5; };

      "@function.method" = { ctermfg = 1; bold = true; };
      "@function.method.call" = { ctermfg = 1; };

      "@constructor" = { ctermfg = 3; bold = true; };
      "@operator" = { ctermfg = 7; };

      "@keyword.coroutine" = { ctermfg = 5; bold = true; italic = true; };
      "@keyword.function" = { ctermfg = 5; bold = true; italic = true; };
      "@keyword.operator" = { ctermfg = 5; };
      "@keyword.import" = { ctermfg = 5; };
      "@keyword.type" = { ctermfg = 5; bold = true; };
      "@keyword.modifier" = { ctermfg = 5; italic = true; };
      "@keyword.repeat" = { ctermfg = 5; bold = true; };
      "@keyword.return" = { ctermfg = 1; bold = true; };
      "@keyword.debug" = { ctermfg = 1; };
      "@keyword.exception" = { ctermfg = 1; bold = true; };

      "@keyword.conditional" = { ctermfg = 5; bold = true; };
      "@keyword.conditional.ternary" = { ctermfg = 5; };

      "@keyword.directive" = { ctermfg = 5; };
      "@keyword.directive.define" = { ctermfg = 5; };

      "@punctuation.delimiter" = { ctermfg = 8; };
      "@punctuation.bracket" = { ctermfg = 7; };
      "@punctuation.special" = { ctermfg = 6; };

      "@comment.documentation" = { ctermfg = 2; italic = true; };

      "@comment.error" = { ctermfg = 0; ctermbg = 1; bold = true; };
      "@comment.warning" = { ctermfg = 0; ctermbg = 3; bold = true; };
      "@comment.todo" = { ctermfg = 0; ctermbg = 3; bold = true; };
      "@comment.note" = { ctermfg = 0; ctermbg = 4; bold = true; };

      "@markup.strong" = { bold = true; };
      "@markup.italic" = { italic = true; };
      "@markup.strikethrough" = { strikethrough = true; };
      "@markup.underline" = { underline = true; };

      "@markup.heading" = { ctermfg = 4; bold = true; };
      "@markup.heading.1" = { ctermfg = 1; bold = true; };
      "@markup.heading.2" = { ctermfg = 3; bold = true; };
      "@markup.heading.3" = { ctermfg = 2; bold = true; };
      "@markup.heading.4" = { ctermfg = 6; bold = true; };
      "@markup.heading.5" = { ctermfg = 4; bold = true; };
      "@markup.heading.6" = { ctermfg = 5; bold = true; };

      "@markup.quote" = { ctermfg = 2; italic = true; };
      "@markup.math" = { ctermfg = 3; };

      "@markup.link" = { ctermfg = 6; underline = true; };
      "@markup.link.label" = { ctermfg = 6; };
      "@markup.link.url" = { ctermfg = 4; underline = true; };

      "@markup.raw" = { ctermfg = 5; };
      "@markup.raw.block" = { ctermfg = 5; };

      "@markup.list" = { ctermfg = 4; };
      "@markup.list.checked" = { ctermfg = 2; bold = true; };
      "@markup.list.unchecked" = { ctermfg = 8; };

      "@diff.plus" = { ctermfg = 2; };
      "@diff.minus" = { ctermfg = 1; };
      "@diff.delta" = { ctermfg = 3; };

      "@tag" = { ctermfg = 1; };
      "@tag.builtin" = { ctermfg = 1; bold = true; };
      "@tag.attribute" = { ctermfg = 3; italic = true; };
      "@tag.delimiter" = { ctermfg = 8; };


      Normal = { ctermfg = 7; ctermbg = "NONE"; };
      LineNr = { ctermfg = 8; };
      CursorLineNr = { ctermfg = 3; bold = true; };
      Visual = { ctermfg = 0; ctermbg = 4; };
      StatusLine = { ctermfg = 7; ctermbg = 0; };
      DiagnosticError = { ctermfg = 1; };
      DiagnosticWarn = { ctermfg = 3; };
      DiagnosticInfo = { ctermfg = 4; };
      DiagnosticHint = { ctermfg = 6; };
      DiagnosticOk = { ctermfg = 2; };

      DiagnosticVirtualTextError = { ctermfg = 1; italic = true; };
      DiagnosticVirtualTextWarn = { ctermfg = 3; italic = true; };
      DiagnosticVirtualTextInfo = { ctermfg = 4; italic = true; };
      DiagnosticVirtualTextHint = { ctermfg = 6; italic = true; };
      DiagnosticVirtualTextOk = { ctermfg = 2; italic = true; };

      DiagnosticUnderlineError = { ctermfg = 1; underline = true; };
      DiagnosticUnderlineWarn = { ctermfg = 3; underline = true; };
      DiagnosticUnderlineInfo = { ctermfg = 4; underline = true; };
      DiagnosticUnderlineHint = { ctermfg = 6; underline = true; };
      DiagnosticUnderlineOk = { ctermfg = 2; underline = true; };

      DiagnosticFloatingError = { ctermfg = 1; ctermbg = 0; };
      DiagnosticFloatingWarn = { ctermfg = 3; ctermbg = 0; };
      DiagnosticFloatingInfo = { ctermfg = 4; ctermbg = 0; };
      DiagnosticFloatingHint = { ctermfg = 6; ctermbg = 0; };
      DiagnosticFloatingOk = { ctermfg = 2; ctermbg = 0; };
      DiagnosticSignError = { ctermfg = 1; bold = true; };
      DiagnosticSignWarn = { ctermfg = 3; bold = true; };
      DiagnosticSignInfo = { ctermfg = 4; bold = true; };
      DiagnosticSignHint = { ctermfg = 6; bold = true; };
      DiagnosticSignOk = { ctermfg = 2; bold = true; };

      LspReferenceText = { ctermbg = 8; };
      LspReferenceRead = { ctermbg = 8; };
      LspReferenceWrite = { ctermbg = 8; underline = true; };
      LspReferenceTarget = { ctermbg = 8; bold = true; };
      LspInlayHint = { ctermfg = 8; italic = true; };
      LspCodeLens = { ctermfg = 8; italic = true; };
      LspCodeLensSeparator = { ctermfg = 8; };
      LspSignatureActiveParameter = { ctermfg = 3; bold = true; underline = true; };

      "@lsp.type.class" = { ctermfg = 3; };
      "@lsp.type.comment" = { ctermfg = 2; italic = true; };
      "@lsp.type.decorator" = { ctermfg = 5; italic = true; };
      "@lsp.type.enum" = { ctermfg = 3; };
      "@lsp.type.enumMember" = { ctermfg = 3; bold = true; };
      "@lsp.type.function" = { ctermfg = 1; bold = true; italic = true; };
      "@lsp.type.interface" = { ctermfg = 3; italic = true; };
      "@lsp.type.macro" = { ctermfg = 5; };
      "@lsp.type.method" = { ctermfg = 1; bold = true; };
      "@lsp.type.namespace" = { ctermfg = 3; };
      "@lsp.type.parameter" = { ctermfg = 6; italic = true; };
      "@lsp.type.property" = { ctermfg = 4; };
      "@lsp.type.struct" = { ctermfg = 3; };
      "@lsp.type.type" = { ctermfg = 3; };
      "@lsp.type.typeParameter" = { ctermfg = 3; italic = true; };
      "@lsp.type.variable" = { ctermfg = 6; };

    };

  plugins.transparent = {
  enable = true;
  autoLoad = true;
    settings.groups = [
	"Normal"
	"NormalNC"
	"Comment"
	"Constant"
	"Special"
	"Identifier"
	"Statement"
	"PreProc"
	"Type"
	"Underlined"
	"Todo"
	"String"
	"Function"
	"Conditional"
	"Repeat"
	"Operator"
	"Structure"
	"LineNr"
	"NonText"
	"SignColumn"
	"CursorLine"
	"CursorLineNr"
	"StatusLine"
	"StatusLineNC"
	"EndOfBuffer"
	];
  };

  plugins.cmp-tabby = {
  enable = true;
  autoLoad = true;
  };

  plugins.treesitter = {
  enable = true;
  autoLoad = true;
  };

  plugins.mini-tabline = {
  enable = true;
  autoLoad = true;
  };

  plugins.conform-nvim = { 
  enable = true; 
  settings.formatters_by_ft = {
  nix = [ "alejandra" ];
      lua = [ "stylua" ];
      python = [ "black" ];
      javascript = [ "prettier" ];
      typescript = [ "prettier" ];
};
  };

  globals.mapleader = " "; 
  plugins.nvim-tree = {
  autoLoad = true; 
  enable = true;
  settings.view = {
  width = 40;
  side = "left";
   
     };
  };
     
    plugins.noice.enable = true;
    plugins.noice.autoLoad = true;
    plugins.web-devicons.enable = true;    
    plugins.telescope.enable = true; 
    plugins.lualine.enable = false;
    plugins.luasnip.enable = true;
    plugins.rustaceanvim.enable = true;
    plugins.lsp.enable = true;
    plugins.jdtls.enable = true;
    plugins.auto-save.enable = true;
    plugins.dotnet.enable = true;
    plugins.fzf-lua.enable = true;
    plugins.git-worktree.enable = true;
    plugins.git-worktree.enableTelescope = true;
    plugins.godot.enable = true;
    plugins.harpoon.enable = true;
    plugins.harpoon.enableTelescope = true;
    plugins.harpoon.autoLoad = true;
    plugins.nix.enable = true;
    plugins.typescript-tools.enable = true;
    plugins.ts-autotag.enable = true;
    plugins.conflict.enable = true;
    plugins.ccc.enable = true;
    plugins.clangd-extensions.enable = true;
    plugins.cmp = {
       enable = true;
       settings.sources = [
          { name = "nvim_lsp"; }
          { name = "path"; }
          { name = "buffer"; }
       ]; 
};
    
    plugins.lsp ={

      servers = {
      angularls.enable = true;
      autocorrect.enable = true;
      zls.enable = true;
      pyright.enable = true;
      nixd.enable = true;
      bashls.enable = true;
      hyprls.enable = true;
      clangd.enable = false;
      ts_ls.enable = true;
      superhtml.enable = true;
      html.enable = true;
      htmx.enable = true;
      cssls.enable = false;
      gopls.enable = true;
      lua_ls.enable = true;
      svelte.enable = true;
      tailwindcss.enable = true;
      postgres_lsp.enable = true;
      sqls.enable = true;
      dockerls.enable = true;
      jsonls.enable = true;
      typos_lsp.enable = true;
      csharp_ls.enable = true;
      vimls.enable = true;
      vue_ls.enable = true;
      gdscript = {
         enable = true;
         package = null; 
      };

      kotlin_lsp = {
         enable = true;
         package = null;
        };
      };  
    };
      
   extraConfigLua = ''  

  vim.api.nvim_create_autocmd("VimEnter", {
    callback = function()
      require("nvim-tree.api").tree.open()
    end,
  })

  require("nvim-tree").setup({
    renderer = {
      highlight_opened_files = "name",

      indent_markers = {
        enable = true,
        icons = {
          corner = "",
          edge = "",
          none = "",
        },
      },

      icons = {
        webdev_colors = true,
        git_placement = "after",

        glyphs = {
          default = "",
          symlink = "",
          bookmark = "󰆤",

          folder = {
            default = "󰲂 ",
            open = " ",
            empty = " ",
            empty_open = " ",
            symlink = " ",
            symlink_open = " ",
            arrow_closed = "",
            arrow_open = "",
          },

          git = {
            unstaged = "󰽂 ",
            staged = " ",
            unmerged = "",
            renamed = "󰑕 ",
            untracked = " ",
            deleted = "󰚃 ",
            ignored = "◌",
          },
        },
      },
    },
  })
    '';
};
}
