package net.thunderbird.core.featureflag.data.configstore

import assertk.assertThat
import assertk.assertions.isFalse
import kotlin.test.Test

class RemoteCatalogConfigTest {

    @Test
    fun `remote catalog should be disabled by default`() {
        // Arrange
        val testSubject = RemoteCatalogConfig()

        // Act
        val enabled = testSubject.enabled

        // Assert
        assertThat(enabled).isFalse()
    }

    @Test
    fun `feature flag config should start with the remote catalog disabled`() {
        // Arrange
        val testSubject = FeatureFlagConfigData()

        // Act
        val enabled = testSubject.remoteCatalogConfig.enabled

        // Assert
        assertThat(enabled).isFalse()
    }
}
