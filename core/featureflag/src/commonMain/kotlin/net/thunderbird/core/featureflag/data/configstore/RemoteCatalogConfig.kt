package net.thunderbird.core.featureflag.data.configstore

import kotlinx.datetime.LocalDateTime
import kotlinx.serialization.Serializable
import net.thunderbird.core.featureflag.model.RemoteCatalogFetchFrequency

@Serializable
@ConsistentCopyVisibility
data class RemoteCatalogConfig internal constructor(
    // defunderbird: the remote catalog is published by the Thunderbird project, so don't fetch it unless
    // it is switched on in the debug settings.
    val enabled: Boolean = false,
    val fetchFrequency: RemoteCatalogFetchFrequency = RemoteCatalogFetchFrequency.Default,
    val lastFetch: LocalDateTime? = null,
    val cacheMetadata: RemoteCatalogCacheMetadata? = null,
)

@Serializable
@ConsistentCopyVisibility
data class RemoteCatalogCacheMetadata internal constructor(
    val eTag: String?,
    val lastModified: String?,
    val contentLength: Long?,
)
