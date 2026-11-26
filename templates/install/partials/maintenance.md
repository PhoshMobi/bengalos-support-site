{% if 'maintainers' not in config.bengalos %}

> [!WARNING]
>
> This device currently has no maintainers. If you want to help out
> and ensure long term support for this device,
> [join us in the BengalOS Matrix room](https://matrix.to/#/#BengalOS:phosh.mobi).
>
> Don't worry if you think you lack the skills, we're there to help.

{% elif config.bengalos.maintainers < 2 %}

> [!IMPORTANT]
>
> This device is looking for additional maintainers. If you want to help out and
> ensure long term support for this device,
> [join us in the BengalOS Matrix room](https://matrix.to/#/#BengalOS:phosh.mobi).
>
> Don't worry if you think you lack the skills, we're there to help.

{% endif %}
