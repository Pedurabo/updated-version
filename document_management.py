import os
import shutil
from datetime import datetime
from werkzeug.utils import secure_filename
from flask import current_app
import mimetypes
import hashlib
import json

class DocumentManager:
    def __init__(self, base_path='uploads'):
        self.base_path = base_path
        self.allowed_extensions = {
            'document': {'pdf', 'doc', 'docx', 'txt', 'rtf'},
            'image': {'jpg', 'jpeg', 'png', 'gif'},
            'spreadsheet': {'xls', 'xlsx', 'csv'},
            'presentation': {'ppt', 'pptx'},
            'archive': {'zip', 'rar', '7z'}
        }
        self.ensure_directories()
    
    def ensure_directories(self):
        """Ensure required directories exist"""
        directories = [
            self.base_path,
            os.path.join(self.base_path, 'academic'),
            os.path.join(self.base_path, 'financial'),
            os.path.join(self.base_path, 'research'),
            os.path.join(self.base_path, 'administrative'),
            os.path.join(self.base_path, 'temp')
        ]
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    def allowed_file(self, filename, category=None):
        """Check if file extension is allowed"""
        if '.' not in filename:
            return False
        ext = filename.rsplit('.', 1)[1].lower()
        if category:
            return ext in self.allowed_extensions.get(category, set())
        return any(ext in exts for exts in self.allowed_extensions.values())
    
    def get_file_hash(self, file_stream):
        """Generate SHA-256 hash of file content"""
        sha256_hash = hashlib.sha256()
        for byte_block in iter(lambda: file_stream.read(4096), b""):
            sha256_hash.update(byte_block)
        file_stream.seek(0)
        return sha256_hash.hexdigest()
    
    def save_file(self, file, category, metadata=None):
        """Save uploaded file with metadata"""
        if not file or not self.allowed_file(file.filename, category):
            raise ValueError('Invalid file type')
        
        # Generate secure filename
        filename = secure_filename(file.filename)
        file_hash = self.get_file_hash(file)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        new_filename = f"{timestamp}_{file_hash[:8]}_{filename}"
        
        # Determine save path
        save_path = os.path.join(self.base_path, category, new_filename)
        
        # Save file
        file.save(save_path)
        
        # Save metadata
        if metadata:
            metadata_path = f"{save_path}.meta"
            with open(metadata_path, 'w') as f:
                json.dump({
                    'original_name': filename,
                    'upload_date': timestamp,
                    'file_hash': file_hash,
                    'category': category,
                    'mime_type': mimetypes.guess_type(filename)[0],
                    'metadata': metadata
                }, f, indent=2)
        
        return {
            'filename': new_filename,
            'path': save_path,
            'hash': file_hash,
            'size': os.path.getsize(save_path),
            'mime_type': mimetypes.guess_type(filename)[0]
        }
    
    def get_file(self, filename, category):
        """Retrieve file information"""
        file_path = os.path.join(self.base_path, category, filename)
        if not os.path.exists(file_path):
            raise FileNotFoundError('File not found')
        
        # Get metadata if exists
        metadata = None
        metadata_path = f"{file_path}.meta"
        if os.path.exists(metadata_path):
            with open(metadata_path, 'r') as f:
                metadata = json.load(f)
        
        return {
            'filename': filename,
            'path': file_path,
            'size': os.path.getsize(file_path),
            'mime_type': mimetypes.guess_type(filename)[0],
            'metadata': metadata
        }
    
    def delete_file(self, filename, category):
        """Delete file and its metadata"""
        file_path = os.path.join(self.base_path, category, filename)
        metadata_path = f"{file_path}.meta"
        
        if os.path.exists(file_path):
            os.remove(file_path)
        if os.path.exists(metadata_path):
            os.remove(metadata_path)
    
    def list_files(self, category=None, filters=None):
        """List files with optional filtering"""
        if category:
            search_path = os.path.join(self.base_path, category)
        else:
            search_path = self.base_path
        
        files = []
        for root, _, filenames in os.walk(search_path):
            for filename in filenames:
                if filename.endswith('.meta'):
                    continue
                
                file_path = os.path.join(root, filename)
                file_info = self.get_file(filename, category or os.path.basename(root))
                
                # Apply filters
                if filters:
                    if 'mime_type' in filters and file_info['mime_type'] != filters['mime_type']:
                        continue
                    if 'size_min' in filters and file_info['size'] < filters['size_min']:
                        continue
                    if 'size_max' in filters and file_info['size'] > filters['size_max']:
                        continue
                    if 'metadata' in filters:
                        metadata = file_info.get('metadata', {})
                        if not all(metadata.get(k) == v for k, v in filters['metadata'].items()):
                            continue
                
                files.append(file_info)
        
        return files
    
    def search_files(self, query, category=None):
        """Search files by name or metadata"""
        files = self.list_files(category)
        results = []
        
        query = query.lower()
        for file in files:
            # Search in filename
            if query in file['filename'].lower():
                results.append(file)
                continue
            
            # Search in metadata
            if file.get('metadata'):
                metadata_str = json.dumps(file['metadata']).lower()
                if query in metadata_str:
                    results.append(file)
        
        return results
    
    def move_file(self, filename, source_category, target_category):
        """Move file between categories"""
        source_path = os.path.join(self.base_path, source_category, filename)
        target_path = os.path.join(self.base_path, target_category, filename)
        
        if not os.path.exists(source_path):
            raise FileNotFoundError('Source file not found')
        
        # Move file
        shutil.move(source_path, target_path)
        
        # Move metadata if exists
        source_meta = f"{source_path}.meta"
        target_meta = f"{target_path}.meta"
        if os.path.exists(source_meta):
            shutil.move(source_meta, target_meta)
            # Update category in metadata
            with open(target_meta, 'r+') as f:
                metadata = json.load(f)
                metadata['category'] = target_category
                f.seek(0)
                json.dump(metadata, f, indent=2)
                f.truncate()
    
    def update_metadata(self, filename, category, metadata_updates):
        """Update file metadata"""
        file_path = os.path.join(self.base_path, category, filename)
        metadata_path = f"{file_path}.meta"
        
        if not os.path.exists(metadata_path):
            raise FileNotFoundError('Metadata not found')
        
        with open(metadata_path, 'r+') as f:
            metadata = json.load(f)
            metadata['metadata'].update(metadata_updates)
            f.seek(0)
            json.dump(metadata, f, indent=2)
            f.truncate()
    
    def create_archive(self, filenames, category, archive_name):
        """Create archive from multiple files"""
        temp_dir = os.path.join(self.base_path, 'temp', datetime.now().strftime('%Y%m%d_%H%M%S'))
        os.makedirs(temp_dir, exist_ok=True)
        
        try:
            # Copy files to temp directory
            for filename in filenames:
                source_path = os.path.join(self.base_path, category, filename)
                if os.path.exists(source_path):
                    shutil.copy2(source_path, temp_dir)
            
            # Create archive
            archive_path = os.path.join(self.base_path, category, f"{archive_name}.zip")
            shutil.make_archive(archive_path[:-4], 'zip', temp_dir)
            
            return {
                'filename': f"{archive_name}.zip",
                'path': archive_path,
                'size': os.path.getsize(archive_path),
                'mime_type': 'application/zip'
            }
        finally:
            # Cleanup temp directory
            shutil.rmtree(temp_dir, ignore_errors=True)
    
    def extract_archive(self, filename, category):
        """Extract archive contents"""
        archive_path = os.path.join(self.base_path, category, filename)
        if not os.path.exists(archive_path):
            raise FileNotFoundError('Archive not found')
        
        extract_dir = os.path.join(self.base_path, category, filename[:-4])
        os.makedirs(extract_dir, exist_ok=True)
        
        shutil.unpack_archive(archive_path, extract_dir)
        
        # Process extracted files
        extracted_files = []
        for root, _, filenames in os.walk(extract_dir):
            for fname in filenames:
                if self.allowed_file(fname):
                    file_path = os.path.join(root, fname)
                    relative_path = os.path.relpath(file_path, extract_dir)
                    new_path = os.path.join(self.base_path, category, relative_path)
                    
                    # Move file to proper location
                    os.makedirs(os.path.dirname(new_path), exist_ok=True)
                    shutil.move(file_path, new_path)
                    
                    extracted_files.append({
                        'filename': relative_path,
                        'path': new_path,
                        'size': os.path.getsize(new_path),
                        'mime_type': mimetypes.guess_type(fname)[0]
                    })
        
        # Cleanup extraction directory
        shutil.rmtree(extract_dir, ignore_errors=True)
        
        return extracted_files 