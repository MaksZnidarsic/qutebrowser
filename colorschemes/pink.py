


def setup(c):

    colors = {
        'fg' : '#ffffff',
        'bg' : '#000000',

        'fg_alt' : '#000000',
        'bg_alt' : '#07060b',

        'subtle' : '#808080',

        'color1' : '#d8bffe',
        'color2' : '#a998d8', # '#b19ede',
        'color3' : '#67609f',
        'color4' : '#f8f088',
        'color5' : '#f7af41',

        'ok' : '#a6e3a1',
        'info' : '#b4cbf0',
        'warning' : '#f8f088',
        'error' : '#ff746c',
    }


    c.colors.completion.category.bg = colors['bg']
    c.colors.completion.category.border.bottom = colors['bg']
    c.colors.completion.category.border.top = colors['bg']
    c.colors.completion.category.fg = colors['fg']

    c.colors.completion.even.bg = colors['bg']
    c.colors.completion.odd.bg = colors['bg_alt']
    c.colors.completion.fg = colors['fg']
    c.colors.completion.match.fg = colors['color1']

    c.colors.completion.item.selected.bg = colors['bg']
    c.colors.completion.item.selected.border.bottom = colors['bg']
    c.colors.completion.item.selected.border.top = colors['bg']
    c.colors.completion.item.selected.fg = colors['color3']
    c.colors.completion.item.selected.match.fg = colors['color1']

    c.colors.completion.scrollbar.bg = colors['bg']
    c.colors.completion.scrollbar.fg = colors['bg']


    c.colors.contextmenu.menu.bg = colors['bg']
    c.colors.contextmenu.menu.fg = colors['fg']

    c.colors.contextmenu.disabled.bg = colors['bg']
    c.colors.contextmenu.disabled.fg = colors['color1']

    c.colors.contextmenu.selected.bg = colors['bg']
    c.colors.contextmenu.selected.fg = colors['color3']


    c.colors.downloads.bar.bg = colors['bg']

    c.colors.downloads.error.bg = colors['bg']
    c.colors.downloads.error.fg = colors['error']
    c.colors.downloads.start.bg = colors['bg']
    c.colors.downloads.start.fg = colors['fg']
    c.colors.downloads.stop.bg = colors['bg']
    c.colors.downloads.stop.fg = colors['color1']

    c.colors.downloads.system.fg = 'none'
    c.colors.downloads.system.bg = 'none'


    c.colors.hints.bg = colors['bg']
    c.colors.hints.fg = colors['fg']
    c.colors.hints.match.fg = colors['color3']
    c.hints.border = '0px'


    c.colors.keyhint.bg = colors['bg']
    c.colors.keyhint.fg = colors['fg']
    c.colors.keyhint.suffix.fg = colors['color3']


    c.colors.messages.error.bg = colors['bg']
    c.colors.messages.error.border = colors['bg']
    c.colors.messages.error.fg = colors['error']

    c.colors.messages.info.bg = colors['bg']
    c.colors.messages.info.border = colors['bg']
    c.colors.messages.info.fg = colors['fg']

    c.colors.messages.warning.bg = colors['bg']
    c.colors.messages.warning.border = colors['bg']
    c.colors.messages.warning.fg = colors['warning']


    c.colors.prompts.bg = colors['bg']
    c.colors.prompts.border = colors['bg']
    c.colors.prompts.fg = colors['fg']

    c.colors.prompts.selected.bg = colors['fg']
    c.colors.prompts.selected.fg = colors['bg']


    c.colors.statusbar.normal.bg = colors['bg']
    c.colors.statusbar.normal.fg = colors['fg']

    c.colors.statusbar.insert.bg = colors['color1']
    c.colors.statusbar.insert.fg = colors['bg']

    c.colors.statusbar.progress.bg = colors['bg']

    c.colors.statusbar.command.bg = colors['bg']
    c.colors.statusbar.command.fg = colors['fg']

    c.colors.statusbar.passthrough.bg = colors['bg']
    c.colors.statusbar.passthrough.fg = colors['fg']

    c.colors.statusbar.caret.bg = colors['bg']
    c.colors.statusbar.caret.fg = colors['fg']
    c.colors.statusbar.caret.selection.bg = colors['bg']
    c.colors.statusbar.caret.selection.fg = colors['color3']

    c.colors.statusbar.url.error.fg = colors['error']
    c.colors.statusbar.url.fg = colors['fg']
    c.colors.statusbar.url.hover.fg = colors['color3']
    c.colors.statusbar.url.success.http.fg = colors['color1']
    c.colors.statusbar.url.success.https.fg = colors['color1']
    c.colors.statusbar.url.warn.fg = colors['warning']

    c.colors.statusbar.private.bg = colors['bg']
    c.colors.statusbar.private.fg = colors['fg']
    c.colors.statusbar.command.private.bg = colors['bg']
    c.colors.statusbar.command.private.fg = colors['fg']


    c.colors.tabs.bar.bg = colors['bg']

    c.colors.tabs.odd.bg = colors['bg_alt']
    c.colors.tabs.odd.fg = colors['fg']

    c.colors.tabs.even.bg = colors['bg']
    c.colors.tabs.even.fg = colors['fg']

    c.colors.tabs.selected.odd.bg = colors['fg']
    c.colors.tabs.selected.odd.fg = colors['bg']

    c.colors.tabs.selected.even.bg = colors['fg']
    c.colors.tabs.selected.even.fg = colors['bg']

    c.colors.tabs.indicator.error = colors['error']
    c.colors.tabs.indicator.system = 'none'


    c.colors.tooltip.bg = colors['bg']
    c.colors.tooltip.fg = colors['fg']


    # c.colors.webpage.bg = '#000000'
