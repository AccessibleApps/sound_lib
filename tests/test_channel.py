from unittest.mock import Mock

import pytest

from sound_lib.channel import ActiveState, Channel


@pytest.mark.parametrize("end", [ActiveState.STOPPED, ActiveState.PAUSED, ActiveState.PAUSED_DEVICE])
def test_play_blocking_waits_through_buffering(end):
    channel = Channel(handle=1)
    channel.free = Mock()
    channel.play = Mock()
    states = [ActiveState.STALLED, ActiveState.PLAYING, ActiveState.STALLED, ActiveState.PLAYING, end]
    channel.is_active = Mock(side_effect=states)

    channel.play_blocking(restart=True)

    channel.play.assert_called_once_with(restart=True)
    assert channel.is_active.call_count == len(states)
