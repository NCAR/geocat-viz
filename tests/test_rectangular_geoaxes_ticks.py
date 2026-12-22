import cartopy.crs as ccrs
import matplotlib.pyplot as plt
import numpy as np
import pytest

from geocat.viz import add_lat_lon_ticklabels, add_major_minor_ticks


@pytest.mark.parametrize("projection", [ccrs.PlateCarree, ccrs.Mercator])
def test_major_minor_ticks_are_drawn_on_rectangular_geoaxes(projection):
    fig, ax = plt.subplots(subplot_kw={"projection": projection()})
    try:
        ax.set_extent([-100, 70, -40, 60], crs=ccrs.PlateCarree())
        fig.canvas.draw()
        before = np.asarray(fig.canvas.buffer_rgba()).copy()
        xlim, ylim = ax.get_xlim(), ax.get_ylim()
        xticks, yticks = ax.get_xticks().copy(), ax.get_yticks().copy()

        add_major_minor_ticks(ax)
        add_lat_lon_ticklabels(ax)
        fig.canvas.draw()

        assert ax.xaxis.get_visible() and ax.yaxis.get_visible()
        assert not np.array_equal(before, np.asarray(fig.canvas.buffer_rgba()))
        assert ax.get_xlim() == xlim and ax.get_ylim() == ylim
        np.testing.assert_array_equal(ax.get_xticks(), xticks)
        np.testing.assert_array_equal(ax.get_yticks(), yticks)
    finally:
        plt.close(fig)


@pytest.mark.parametrize("projection", [None, ccrs.Orthographic()])
def test_major_minor_ticks_do_not_force_other_axes_visible(projection):
    fig, ax = plt.subplots(subplot_kw={"projection": projection})
    try:
        ax.xaxis.set_visible(False)
        ax.yaxis.set_visible(False)
        add_major_minor_ticks(ax)
        assert not ax.xaxis.get_visible()
        assert not ax.yaxis.get_visible()
    finally:
        plt.close(fig)


def test_major_minor_ticks_preserve_manually_selected_ticks():
    fig, ax = plt.subplots(subplot_kw={"projection": ccrs.PlateCarree()})
    try:
        ax.set_extent([-100, 70, -40, 60], crs=ccrs.PlateCarree())
        x_values, y_values = [-75, 0, 45], [-25, 0, 20]
        ax.set_xticks(x_values, crs=ccrs.PlateCarree())
        ax.set_yticks(y_values, crs=ccrs.PlateCarree())
        xlim, ylim = ax.get_xlim(), ax.get_ylim()
        add_major_minor_ticks(ax)
        assert ax.get_xlim() == xlim and ax.get_ylim() == ylim
        np.testing.assert_array_equal(ax.get_xticks(), x_values)
        np.testing.assert_array_equal(ax.get_yticks(), y_values)
    finally:
        plt.close(fig)
